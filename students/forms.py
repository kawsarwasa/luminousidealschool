from uuid import uuid4

from django import forms
from django.conf import settings
from django.utils import timezone

from academics.models import ClassSection, ClassSubject
from core.identity import digits, phone
from .models import Guardian, Student

PROFILE = ("name_bn", "name_en", "date_of_birth", "birth_registration_no", "gender",
           "blood_group", "religion", "present_address", "permanent_address", "previous_school")


class Registration(forms.ModelForm):
    operation = forms.UUIDField(widget=forms.HiddenInput, initial=uuid4)
    guardian_name = forms.CharField(label="প্রধান অভিভাবকের নাম", max_length=200, required=False)
    guardian_phone = forms.CharField(label="প্রধান ফোন", max_length=32, validators=[phone], required=False)
    relationship = forms.ChoiceField(label="সম্পর্ক")
    emergency_phone = forms.CharField(label="জরুরি ফোন (ঐচ্ছিক)", max_length=32, validators=[phone], required=False)
    place = forms.ModelChoiceField(ClassSection.objects.none(), label="শ্রেণি ও শাখা")
    roll = forms.IntegerField(label="রোল (খালি রাখলে স্বয়ংক্রিয়)", min_value=1, max_value=2147483647, required=False)

    class Meta:
        model = Student
        fields = PROFILE
        widgets = {"date_of_birth": forms.DateInput(attrs={"type": "date"}),
                   "present_address": forms.Textarea(attrs={"rows": 2}),
                   "permanent_address": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, request, *, places=None, application=False):
        super().__init__(request.POST if request.method == "POST" else None, instance=Student(school=request.school))
        self.fields["gender"] = forms.ChoiceField(label="লিঙ্গ", choices=getattr(settings, "SCHOOL_GENDERS", {}))
        self.fields["relationship"].choices = getattr(settings, "SCHOOL_RELATIONSHIPS", {})
        today = timezone.localdate()
        active = dict(school=request.school, status="active", academic_year__status="active",
                      academic_year__start_date__lte=today, academic_year__end_date__gte=today)
        qs = ClassSection.objects.filter(**active).select_related("academic_year","grade","section","medium","shift","group")
        if places is not None:
            qs = qs.filter(pk__in=places)
        self.fields["place"].queryset = qs
        if application or "M06:assign_optional_subject" in request.grants:
            self.fields["optional"] = forms.ModelChoiceField(
                ClassSubject.objects.filter(**active, subject_type="optional").select_related(
                    "academic_year","grade","medium","group","subject"), label="ঐচ্ছিক বিষয়", required=False)
        if not application and "M06:view_authorized_guardian_details" in request.grants:
            self.fields["guardian"] = forms.ModelChoiceField(
                Guardian.objects.filter(school=request.school).exclude(phone=None),
                label="যাচাই করা অভিভাবক পুনর্ব্যবহার (অথবা নতুন নাম ও ফোন দিন)", required=False)

    def clean_birth_registration_no(self):
        value = digits(self.cleaned_data["birth_registration_no"])
        if value and not (value.isascii() and value.isdigit()):
            raise forms.ValidationError("শুধু সংখ্যা লিখুন।")
        return value

    def clean_date_of_birth(self):
        date = self.cleaned_data["date_of_birth"]
        if date >= timezone.localdate():
            raise forms.ValidationError("জন্মতারিখ যাচাই করুন।")
        return date

    def clean(self):
        data = super().clean()
        for key in ("guardian", "optional"):
            if self.data.get(key) and key not in self.fields:
                raise forms.ValidationError("অনুমোদিত বিকল্প নির্বাচন করুন।")
        if data.get("guardian"):
            if data.get("guardian_name") or data.get("guardian_phone"):
                raise forms.ValidationError("নতুন ও পুরনো অভিভাবক একসঙ্গে দেওয়া যাবে না।")
        elif not (data.get("guardian_name") and data.get("guardian_phone")):
            raise forms.ValidationError("প্রধান অভিভাবকের নাম ও ফোন দিন।")
        for key in ("guardian_phone","emergency_phone"):
            data[key] = digits(data.get(key))
        if data.get("optional") and data.get("place") and not data["place"].compatible(data["optional"]):
            self.add_error("optional", "শ্রেণি বা মাধ্যম মিলছে না।")
        return data
