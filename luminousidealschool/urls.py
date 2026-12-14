from admissions import public as public_admission
from admissions import reports as admission_reports
from cms.views import desk as cms_desk
from dashboard.views import entry as dashboard_entry
from admissions import views as admission_views
from students import views as student_views
from staff import views as staff_views
from curriculum import views as curriculum_views
from academics import mapping, views as academic_views
from django.http import JsonResponse
from django.urls import include, path
from accounts import office as account_office, views as auth_views
from schools import views as school_views
from django.views.decorators.http import require_GET

@require_GET
def health(request):
    # Process liveness only, not database readiness.
    return JsonResponse({"status": "alive"})

urlpatterns = [
    path("admission/", public_admission.apply, name="online_sessions"),
    path("admission/apply/<uuid:pk>/", public_admission.apply, name="online_apply"),
    path("admission/track/", public_admission.track, name="tracking"),
    path("office/cms/", cms_desk, name="cms"),
    path("office/cms/<uuid:pk>/", cms_desk, name="cms_item"),
    path("dashboard/", dashboard_entry, name="dashboard"),
    path("dashboard.html", dashboard_entry, name="dashboard_legacy"),
    path("office/admissions/", admission_views.desk, name="admissions"),
    path("office/admissions/<uuid:pk>/report/", admission_reports.report, name="admission_report"),
    path("office/admissions/<uuid:pk>/new/", admission_views.apply, name="new_application"),
    path("office/admissions/<uuid:pk>/", admission_views.detail, name="application"),
    path("office/students/", student_views.directory, name="students"),
    path("office/students/<uuid:pk>/", student_views.directory, name="student"),
    path("office/people/<slug:page>/", staff_views.people, name="people"),
    path("office/curriculum/<slug:page>/", curriculum_views.builder, name="builder"),
    path("office/curriculum/<slug:kind>/<uuid:pk>/", curriculum_views.detail, name="version"),
    path("office/academics/mapping/", mapping.mapping, name="annual_mapping"),
    path("office/academics/<slug:page>/", academic_views.catalog, name="academic"),
    path("login/", auth_views.login, name="login"),
    path("account/claim/", auth_views.claim, name="claim"),
    path("account/forgot/", auth_views.forgot, name="forgot"),
    path("logout/", auth_views.logout, name="logout"),
    path("office/", school_views.office, name="office"),
    path("office/access/<slug:page>/", account_office.directory, name="accounts_page"),
    path("office/settings/<slug:page>/", school_views.settings_page, name="settings_page"),
    path("office/changes/<uuid:pk>/", school_views.change_detail, name="change_detail"),
    path("health/", health, name="health"),
    path("", include("website.urls")),
]
