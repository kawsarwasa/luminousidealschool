from django import forms
from django.conf import settings

from .config_models import MEDIUMS, AcademicYear, DocumentTemplate, Holiday, SchoolSettings
from .forms import SchoolIdentityForm

WEEKDAYS = ["সোমবার", "মঙ্গলবার", "বুধবার", "বৃহস্পতিবার", "শুক্রবার", "শনিবার", "রবিবার"]


class DateInput(forms.DateInput):
    input_type = "date"

    def __init__(self):
        super().__init__(format="%Y-%m-%d")


class ProfileForm(SchoolIdentityForm):
    class Meta(SchoolIdentityForm.Meta):
        labels = dict(name_bn="বিদ্যালয়ের বাংলা নাম", name_en="ইংরেজি নাম", eiin="EIIN", board="শিক্ষা বোর্ড",
                      established_year="প্রতিষ্ঠার বছর", address="ঠিকানা", phone="ফোন", email="ইমেইল")
        widgets = {"address": forms.Textarea(attrs={"rows": 2})}


class YearForm(forms.ModelForm):
    class Meta:
        model = AcademicYear
        fields = ("name", "start_date", "end_date")
        widgets = {"start_date": DateInput, "end_date": DateInput}

    def clean(self):
        data = super().clean()
        if data.get("start_date") and data.get("end_date") and data["end_date"] < data["start_date"]:
            raise forms.ValidationError("শেষের তারিখ শুরুর আগে হতে পারে না।")
        if data.get("name") and AcademicYear.objects.filter(school=self.instance.school, name__iexact=data["name"]).exists():
            raise forms.ValidationError("এই শিক্ষাবর্ষ ইতিমধ্যে আছে।")
        return data


class MediumForm(forms.Form):
    enabled = forms.MultipleChoiceField(label="চালু মাধ্যম", choices=MEDIUMS, widget=forms.CheckboxSelectMultiple)
    default = forms.ChoiceField(label="প্রধান মাধ্যম", choices=MEDIUMS)

    def clean(self):
        data = super().clean()
        if data.get("default") not in data.get("enabled", ()):
            raise forms.ValidationError("প্রধান মাধ্যমটি চালু থাকতে হবে।")
        return data


class LocalizationForm(forms.ModelForm):
    class Meta:
        model = SchoolSettings
        fields = ("default_language", "document_language", "date_format", "time_format")


class WeekForm(forms.Form):
    days = forms.TypedMultipleChoiceField(label="কর্মদিবস", coerce=int, choices=list(enumerate(WEEKDAYS)),
                                          widget=forms.CheckboxSelectMultiple)


class HolidayForm(forms.ModelForm):
    holiday_type = forms.ChoiceField(label="ছুটির ধরন")

    class Meta:
        model = Holiday
        fields = ("title", "start_date", "end_date", "holiday_type")
        widgets = {"start_date": DateInput, "end_date": DateInput}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["holiday_type"].choices = getattr(settings, "SCHOOL_HOLIDAY_TYPES", {})

    def clean(self):
        data = super().clean()
        year = self.instance.academic_year
        a, b = data.get("start_date"), data.get("end_date")
        if a and b and not year.start_date <= a <= b <= year.end_date:
            raise forms.ValidationError("ছুটির তারিখ নির্বাচিত শিক্ষাবর্ষের মধ্যে হতে হবে।")
        return data


class TemplateForm(forms.ModelForm):
    document_type = forms.ChoiceField(label="নথির ধরন")
    paper_size = forms.ChoiceField(label="কাগজের মাপ")

    class Meta:
        model = DocumentTemplate
        fields = ("document_type", "name", "paper_size", "header", "footer", "show_logo")
        widgets = {"header": forms.Textarea(attrs={"rows": 3}), "footer": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.sizes = getattr(settings, "SCHOOL_DOCUMENT_SIZES", {})
        self.fields["document_type"].choices = [(k, k) for k in self.sizes]
        self.fields["paper_size"].choices = [(s, s) for s in sorted({s for sizes in self.sizes.values() for s in sizes})]

    def clean(self):
        data = super().clean()
        if data.get("paper_size") not in self.sizes.get(data.get("document_type"), ()):
            raise forms.ValidationError("এই নথির জন্য কাগজের মাপ অনুমোদিত নয়।")
        return data
