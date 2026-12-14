from django.urls import reverse

ACCOUNT_PAGES = {
    "roles": ("রোল ব্যবস্থাপনা", "view_search_roles"),
    "users": ("ব্যবহারকারী", "view_search_users"),
    "permissions": ("পারমিশন তালিকা", "view_module_action_registry"),
    "logins": ("লগইনের ইতিহাস", "view_login_history"),
    "sessions": ("চলমান সেশন", "read_authorized_sessions"),
}


def access_navigation(request):
    return [dict(title=title, detail="অ্যাকাউন্ট ও অনুমতি", url=reverse("accounts_page", args=[key]))
            for key, (title, grant) in ACCOUNT_PAGES.items() if "M05:" + grant in request.grants]


PAGES = {
    "profile": ("বিদ্যালয়ের পরিচিতি", "নাম, ঠিকানা, বোর্ড ও যোগাযোগ", "view_school_profile"),
    "years": ("শিক্ষাবর্ষ", "সময়সীমা ও চলতি শিক্ষাবর্ষ", "view_academic_years"),
    "medium": ("শিক্ষার মাধ্যম", "ভার্সন ও প্রধান মাধ্যম", "manage_academic_mediums"),
    "calendar": ("শিক্ষাপঞ্জি", "কর্মদিবস ও ছুটি", "view_academic_calendar"),
    "locale": ("ভাষা ও সময়", "ভাষা, তারিখ ও সময়ের বিন্যাস", "manage_localization_settings"),
    "templates": ("নথির টেমপ্লেট", "খসড়া ও নমুনা", "create_template_draft"),
    "changes": ("পরিবর্তনের ইতিহাস", "প্রস্তাব, সিদ্ধান্ত ও কার্যকর সংস্করণ", "read_configuration_history"),
}


def menu(request):
    sections = []
    if "M02:preview_content" in request.grants:
        sections.append(dict(title="ওয়েবসাইট প্রকাশনা", detail="নোটিশ, অনুষ্ঠান ও তথ্য প্রকাশ", url=reverse("cms")))
    if "M10:view_admission_overview" in request.grants:
        sections.append(dict(title="ভর্তি", detail="আবেদন, যাচাই, আসন ও চূড়ান্ত ভর্তি", url=reverse("admissions")))
    if "M06:view_search_students" in request.grants:
        sections.append(dict(title="শিক্ষার্থী", detail="নিবন্ধন, অভিভাবক, রোল ও বিষয়", url=reverse("students")))
    if "M12:academic_structure_report" in request.grants:
        sections.append(dict(title="একাডেমিক কাঠামো", detail="শ্রেণি, শাখা, শিফট, কক্ষ ও বিষয়",
                             url=reverse("academic", args=["classes"])))
    if "M13:curriculum_hierarchy_report" in request.grants:
        sections.append(dict(title="শিক্ষাক্রম ও সিলেবাস", detail="বিষয়, অধ্যায়, পাঠ ও অনুমোদন",
                             url=reverse("builder", args=["curriculum"])))
    from staff.views import PAGES as people_pages
    first = next((key for key, row in people_pages.items() if row[2] in request.grants), None)
    if first:
        sections.append(dict(title="শিক্ষক ও কর্মচারী", detail="মানবসম্পদ, নিয়োগ, দায়িত্ব ও ছুটি", url=reverse("people", args=[first])))
    return sections + [{"title": title, "detail": detail, "url": reverse("settings_page", args=[key])}
            for key, (title, detail, grant) in PAGES.items() if "M04:" + grant in request.grants] + access_navigation(request)
