from django import forms
from django.utils import timezone
from django.utils.text import slugify

from .models import TYPES
from .services import author_action


class DraftForm(forms.Form):
    kind = forms.ChoiceField(label="প্রকাশনার ধরন")
    title_bn = forms.CharField(label="বাংলা শিরোনাম বা প্রশ্ন", max_length=200)
    text_bn = forms.CharField(label="বাংলা লেখা", max_length=12000, widget=forms.Textarea(attrs={"rows":5}))
    title_en = forms.CharField(label="ইংরেজি শিরোনাম", max_length=200, required=False)
    text_en = forms.CharField(label="ইংরেজি লেখা", max_length=12000, required=False, widget=forms.Textarea(attrs={"rows":5}))
    slug = forms.SlugField(label="লিংকের শেষ অংশ (খালি রাখলে স্বয়ংক্রিয়)",max_length=180,allow_unicode=True, required=False)
    date = forms.DateField(label="অনুষ্ঠানের তারিখ",widget=forms.DateInput(attrs={"type":"date"}),required=False)
    consent = forms.BooleanField(label="মতামত প্রকাশে অভিভাবকের সম্মতি নথিভুক্ত আছে",required=False)
    summary = forms.CharField(label="পরিবর্তনের বিবরণ",max_length=500,required=False)

    def __init__(self, grants, item, data=None):
        initial = {}
        if item:
            snap = item.draft_version.content_snapshot
            initial = dict(kind=item.content_type, slug=item.slug, date=snap.get("date"),
                           title_bn=snap["bn"]["title"],text_bn=snap["bn"]["text"],
                           title_en=snap.get("en",{}).get("title"),text_en=snap.get("en",{}).get("text"))
        super().__init__(data,initial=initial)
        self.fields["kind"].choices = [(k,v[0]) for k,v in TYPES.items() if author_action(k,bool(item)) in grants]
        if item:
            self.fields["kind"].disabled = self.fields["slug"].disabled = True
        if "M02:multilingual_content" not in grants:
            del self.fields["title_en"], self.fields["text_en"]

    def clean(self):
        data = super().clean()
        if bool(data.get("title_en")) != bool(data.get("text_en")):
            self.add_error(None,"ইংরেজি শিরোনাম ও লেখা একসঙ্গে দিন।")
        if data.get("kind") == "event" and not data.get("date"):
            self.add_error("date","অনুষ্ঠানের তারিখ প্রয়োজন।")
        if data.get("kind") != "event":
            data["date"] = None
        if not data.get("slug"):
            data["slug"] = slugify(data.get("title_en") or data.get("title_bn",""),allow_unicode=True)[:180]
            if not data["slug"]:
                self.add_error("slug","একটি স্বতন্ত্র লিংক দিন।")
        return data


class Timing(forms.Form):
    start = forms.DateTimeField(label="নির্ধারিত প্রকাশের সময় (ঢাকা)", required=False,
                                widget=forms.DateTimeInput(attrs={"type":"datetime-local"}))
    expiry = forms.DateTimeField(label="মেয়াদ শেষ (ঐচ্ছিক)", required=False,
                                 widget=forms.DateTimeInput(attrs={"type":"datetime-local"}))

    def clean(self):
        data = super().clean()
        start, end = data.get("start"), data.get("expiry")
        if self.data.get("action") == "schedule":
            if not start or start <= timezone.now():
                self.add_error("start","ভবিষ্যতের সময় দিন।")
        elif start:
            self.add_error("start","নির্ধারিত সময়ে প্রকাশের বোতাম ব্যবহার করুন।")
        if end and end <= (start or timezone.now()):
            self.add_error("expiry","প্রকাশের পরের সময় দিন।")
        return data
