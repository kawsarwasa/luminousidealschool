"""Loopback-only demonstration in a newly created disposable PostgreSQL database.

Usage: python demo.py [--temporary] [--check] [--with-mfa] [--port 8000]. No application database is opened.
"""
import argparse
from contextlib import contextmanager, nullcontext
from scripts.local_postgres import temporary_cluster
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import secrets
import tempfile
from uuid import UUID, uuid4

from cryptography.fernet import Fernet
import psycopg
from psycopg import sql


@contextmanager
def sandbox_database():
    host = os.getenv("POSTGRES_HOST", "127.0.0.1")
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise SystemExit("Only local PostgreSQL is allowed for the demo.")
    name = "luminous_demo_" + uuid4().hex
    with psycopg.connect(dbname="postgres", user=os.getenv("POSTGRES_USER", "luminous_school"),
                         password=os.getenv("POSTGRES_PASSWORD", ""), host=host, hostaddr="::1" if host=="::1" else "127.0.0.1",
                         port=int(os.getenv("POSTGRES_PORT", "5432")), connect_timeout=5, autocommit=True) as db:
        db.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(name)))
        try:
            yield name
        finally:
            db.execute(sql.SQL("DROP DATABASE {} WITH (FORCE)").format(sql.Identifier(name)))


def configure(name, path):
    if not name.startswith("luminous_demo_"):
        raise RuntimeError("Refusing to reuse an application database")
    os.environ.update(POSTGRES_DB=name, DJANGO_SETTINGS_MODULE="luminousidealschool.settings",
        POSTGRES_HOST="::1" if os.getenv("POSTGRES_HOST") == "::1" else "127.0.0.1",
        DJANGO_SECRET_KEY=secrets.token_urlsafe(64), DJANGO_DEBUG="1", DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1",
        LUMINOUS_SCHOOL_ID=str(uuid4()), LUMINOUS_MFA_KEYS=Fernet.generate_key().decode(),
        LUMINOUS_PERMISSION_REVIEW_FILE=str(path), LUMINOUS_PERMISSION_REVIEW_SHA256="",
        LUMINOUS_SMTP_HOST="", LUMINOUS_SMTP_USER="", LUMINOUS_SMTP_PASSWORD="", LUMINOUS_FROM_EMAIL="",
        LUMINOUS_BOOTSTRAP_SHA256="")
    import django
    django.setup()
    from django.conf import settings
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_database()")
        if cursor.fetchone()[0] != name:
            raise RuntimeError("Unexpected database")
    settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
    settings.SESSION_COOKIE_NAME = "luminous_demo_session"
    settings.CSRF_COOKIE_NAME = "luminous_demo_csrf"
    settings.SCHOOL_GENDERS = {"female": "ছাত্রী", "male": "ছাত্র", "other": "অন্যান্য"}
    settings.SCHOOL_RELATIONSHIPS = {"mother": "মা", "father": "বাবা", "guardian": "অভিভাবক"}
    settings.DIRECT_STUDENT_REGISTRATION = True
    settings.ADMISSION_HOLD_HOURS = 24
    settings.ADMISSION_MANUAL_REVIEW = True
    settings.SCHOOL_HOLIDAY_TYPES = {"demo": "নমুনা ছুটি"}
    settings.SCHOOL_DOCUMENT_SIZES = {"sample": ["A4", "A5"]}
    settings.DEMO_MODE = True


def populate(path, *, with_mfa):
    from django.conf import settings
    from django.utils import timezone
    from accounts.models import Permission, Role, RolePermission, SchoolSecurityPolicy, User, UserRole
    from accounts.registry_review import _read
    from accounts.review import source_digest
    from academics.models import SchoolClass, Section, Shift, Subject, ClassSection, ClassSubject
    from schools.models import AcademicYear, Medium, School, SchoolSettings, WorkingDay

    folder = settings.BASE_DIR / "docs/master/permissions/STEP_00.07_R1"
    decisions = {}
    for row in _read(folder, "04_Grantable_Permission_Registry.csv"):
        key = row["action_key"]
        decisions[key] = None
        if row["module_code"] in {"M02", "M03", "M04", "M05", "M06", "M07", "M08", "M09", "M10", "M11", "M12", "M13"} and row["scope_kind"] == "school":
            decisions[key] = {"scope": "school", "privileged_mfa": True}
    path.write_text(json.dumps(dict(school_id=settings.LUMINOUS_SCHOOL_ID, decisions=decisions,
        reviewer="synthetic test fixture", review_revision="DEMO ONLY", authority_decision="Disposable database only",
        approved=True, source_digest=source_digest(folder))), encoding="utf-8")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    settings.PERMISSION_REVIEW_SHA256 = digest
    school = School.objects.create(id=UUID(settings.LUMINOUS_SCHOOL_ID), name_bn="লুমিনাস আইডিয়াল স্কুল", address="নমুনা ঠিকানা")
    SchoolSecurityPolicy.objects.create(school=school, mfa_policy={"review_sha256": digest})
    role = Role.objects.create(school=school, name="Demo operator")
    grants = []
    for key, entry in decisions.items():
        if entry:
            module, code = key.split(":")
            grants.append(Permission(module_code=module, action_code=code, scope_kind="school", requires_privileged_mfa=True))
    Permission.objects.bulk_create(grants)
    RolePermission.objects.bulk_create([RolePermission(school=school, permission=p, role=role) for p in grants])
    passwords = {}
    demo_ids = []
    for username in ("demo", "reviewer"):
        user = User.objects.create_user(username, school, User.Identity.UNLINKED_ADMIN, mfa_required=with_mfa)
        passwords[username] = secrets.token_urlsafe(20)
        user.set_password(passwords[username])
        user.is_active, user.force_password_change, user.activated_at = True, False, timezone.now()
        user.save()
        demo_ids.append(user.pk)
        UserRole.objects.create(school=school, role=role, user=user)
    year = timezone.localdate().year
    years = [AcademicYear.objects.create(school=school, name=str(y), start_date=date(y, 1, 1),
        end_date=date(y, 12, 31), status="active" if y == year else "draft") for y in (year, year+1)]
    for day in range(7):
        WorkingDay.objects.create(school=school, academic_year=years[0], weekday=day, is_working=day not in (4,5))
    medium = Medium.objects.create(school=school, name="বাংলা ভার্সন", code="BN_VERSION")
    SchoolSettings.objects.create(school=school, default_medium=medium)
    grade = SchoolClass.objects.create(school=school, name_bn="ষষ্ঠ", level_order=6)
    section = Section.objects.create(school=school, name="ক")
    shift = Shift.objects.create(school=school, name="সকাল", start_time="08:00", end_time="13:00")
    ctx = dict(school=school, academic_year=years[0], grade=grade, medium=medium)
    place = ClassSection.objects.create(**ctx, section=section, shift=shift, capacity=40)
    for code, title in [("BN", "বাংলা"), ("MATH", "গণিত")]:
        subject = Subject.objects.create(school=school, name_bn=title, subject_code=code)
        ClassSubject.objects.create(**ctx, subject=subject, subject_type="compulsory", weekly_periods=5)
    populate_admission(school,years[0],place,User.objects.get(username="demo"),user)
    if not with_mfa:
        settings.DEMO_PASSWORD_DATABASE = settings.DATABASES["default"]["NAME"]
        settings.DEMO_PASSWORD_USERS = tuple(demo_ids)
    return passwords


def populate_admission(school,year,place,author,reviewer):
    from types import SimpleNamespace
    from django.conf import settings
    from django.db import transaction
    from admissions.models import Session, Quota
    from cms.services import release, save_draft

    if not settings.DEMO_MODE or not settings.DATABASES["default"]["NAME"].startswith("luminous_demo_"):
        raise RuntimeError("Disposable demo only")
    with transaction.atomic():
        session = Session.objects.create(school=school,academic_year=year,title="নমুনা ভর্তি",
            start_date=year.start_date,end_date=year.end_date,status="open")
        Quota.objects.create(school=school,session=session,class_section=place,seat_limit=15)
        editor = SimpleNamespace(school=school,user=author,grants={"M02:save_content_draft","M02:create_page",
            "M02:multilingual_content","M02:notice_management"})
        publisher = SimpleNamespace(school=school,user=reviewer,grants={"M02:publish_content","M02:preview_content"})
        item = save_draft(editor,None,dict(kind="admission",slug="demo-admission",summary="Demo",
            title_bn="নমুনা ভর্তি",text_bn="এটি ডেমো। বাস্তব ব্যক্তিগত তথ্য দেবেন না। আবেদনটি শুধু পরীক্ষার জন্য।",
            title_en="Demo admissions",text_en="Use only fictional details for this demonstration."))
        release(publisher,item,None)
        for i,(bn,en) in enumerate([
            ("অভিভাবক ও শিক্ষক সভা","Parent–teacher meeting"),
            ("বার্ষিক পরীক্ষার সময়সূচি","Annual examination schedule"),
            ("নতুন শিক্ষাবর্ষে ভর্তির তথ্য","Admission information for the new academic session"),
        ]):
            notice = save_draft(editor,None,dict(kind="notice",slug=f"demo-{i}",summary="Demo",
                title_bn=bn,text_bn="এটি ডেমোর নমুনা নোটিশ।",title_en=en,text_en="Sample notice for the demo."))
            release(publisher,notice,None)
        populate_classroom(school,year,place,author)
    settings.ONLINE_ADMISSION = dict(sessions={str(session.pk):True}, requires_files=False,
        declaration="demo-admission", submit_per_minute=10,track_per_minute=20,tracking_hours=24)


def populate_classroom(school,year,place,author):
    from types import SimpleNamespace
    from django.utils import timezone
    from academics.models import ClassSection, ClassSubject, SchoolClass, Subject
    from accounts.access import school_grants
    from accounts.models import SchoolSecurityPolicy
    from hr.models import Department, Designation, EmploymentType
    from staff.models import Staff
    from staff.views import save_person
    from students.services import register

    grants = school_grants(author,SchoolSecurityPolicy.objects.get(school=school))
    request = SimpleNamespace(school=school,user=author,grants=grants)
    department = Department.objects.create(school=school,name="শিক্ষা বিভাগ")
    designation = Designation.objects.create(school=school,name="সহকারী শিক্ষক",staff_type="teacher",department=department)
    employment = EmploymentType.objects.create(school=school,name="পূর্ণকালীন")
    for i in range(1,4):
        teacher = Staff(school=school,staff_type="teacher",name_bn=f"নমুনা শিক্ষক {i}",name_en=f"Demo Teacher {i}",
            joining_date=year.start_date,phone=f"00000000{i}",designation=designation,employment_type=employment)
        save_person(request,SimpleNamespace(cleaned_data={"mediums":[place.medium]},changed_data=["name_bn"]),
                    teacher,"M07:register_teacher")
    number = 0
    today = timezone.localdate()
    for level,(name,count) in enumerate(zip(["প্রথম","দ্বিতীয়","তৃতীয়","চতুর্থ","পঞ্চম","ষষ্ঠ"],[4,6,3,5,4,6]),1):
        target = place
        if level != 6:
            grade = SchoolClass.objects.create(school=school,name_bn=name,level_order=level)
            ctx = dict(school=school,academic_year=year,medium=place.medium,grade=grade)
            target = ClassSection.objects.create(**ctx,section=place.section,shift=place.shift,capacity=40)
            for subject in Subject.objects.filter(school=school):
                ClassSubject.objects.create(**ctx,subject=subject,subject_type="compulsory",weekly_periods=5)
        for _ in range(count):
            number += 1
            register(request,dict(operation=uuid4(),name_bn=f"নমুনা শিক্ষার্থী {number}",
                name_en=f"Demo Student {number}",date_of_birth=date(today.year-5-level,1,1),
                birth_registration_no=None,gender="female" if number%2 else "male",blood_group=None,
                religion=None,present_address="নমুনা ঠিকানা",permanent_address=None,previous_school=None,
                guardian_name=f"নমুনা অভিভাবক {number}",guardian_phone=f"000000{number:03}",
                emergency_phone=None,relationship="guardian",place=target))


def smoke(passwords, *, with_mfa):
    from base64 import b32decode
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.twofactor.totp import TOTP
    from django.test import Client
    from django.test.utils import setup_test_environment
    from django.utils import timezone
    setup_test_environment()
    for name, password in passwords.items():
        client = Client(enforce_csrf_checks=True)
        client.get("/login/")
        def post(**data):
            return client.post("/login/", {**data, "csrfmiddlewaretoken": client.cookies["luminous_demo_csrf"].value})
        if post(username=name, password="wrong").status_code != 200 or client.session.get("operator"):
            raise RuntimeError("Incorrect password accepted")
        result = post(username=name, password=password)
        if with_mfa:
            raw = result.context["setup_key"]
            otp = TOTP(b32decode(raw), 6, hashes.SHA1(), 30).generate(timezone.now().timestamp()).decode()
            result = post(stage="verify", code=otp)
        if result.status_code != 302 or result.url != "/dashboard/":
            raise RuntimeError("Demo sign-in failed")
        for route in ("/", "/en/", "/admission/", "/admission/track/", "/office/cms/", "/dashboard.html", "/dashboard/", "/office/", "/office/academics/classes/", "/office/curriculum/curriculum/",
                      "/office/students/", "/office/people/teachers/", "/office/admissions/"):
            if client.get(route).status_code != 200:
                raise RuntimeError(f"Demo check failed for {route}")
        if not with_mfa:
            from accounts.models import MfaCredential, UserSession
            from django.test import override_settings
            if MfaCredential.objects.exists() or UserSession.objects.filter(mfa_verified_at__isnull=False).exists():
                raise RuntimeError("Password-only demo recorded an MFA proof")
            with override_settings(DEMO_PASSWORD_USERS=()):
                if client.get("/dashboard/").status_code != 302:
                    raise RuntimeError("Demo session accepted outside its launch")
        client.post("/logout/", {"csrfmiddlewaretoken": client.cookies["luminous_demo_csrf"].value})
        if client.get("/dashboard/").status_code != 302:
            raise RuntimeError("Demo logout failed")
    print("Both demo logins and logout verified.", "MFA on." if with_mfa else "Password only.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--temporary", action="store_true", help="Start a private local PostgreSQL cluster")
    parser.add_argument("--with-mfa", action="store_true", help="Exercise authenticator enrollment in the demo")
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error("Use a port between 1024 and 65535.")
    try:
        cluster = temporary_cluster() if args.temporary else nullcontext()
        with cluster, tempfile.TemporaryDirectory() as folder, sandbox_database() as name:
            path = Path(folder)/"synthetic.json"
            configure(name, path)
            from django.core.management import call_command
            from django.db import connections
            try:
                call_command("migrate", interactive=False, verbosity=0)
                passwords = populate(path, with_mfa=args.with_mfa)
                if args.check:
                    smoke(passwords, with_mfa=args.with_mfa)
                else:
                    print(f"DEMO ONLY | http://127.0.0.1:{args.port}/login/")
                    for user, password in passwords.items():
                        print(f"{user}   {password}")
                    print("Use an authenticator app." if args.with_mfa else "Password only. No authenticator needed.")
                    print("No real data. Ctrl+C closes this temporary school.", flush=True)
                    call_command("runserver", f"127.0.0.1:{args.port}", use_reloader=False)
            finally:
                connections.close_all()
    except psycopg.Error as exc:
        raise SystemExit(f"Local PostgreSQL error ({exc.sqlstate or 'connection'}). Check POSTGRES_USER, "
                         "POSTGRES_PASSWORD, POSTGRES_PORT and permission to create a temporary database.") from None


if __name__ == "__main__":
    main()
