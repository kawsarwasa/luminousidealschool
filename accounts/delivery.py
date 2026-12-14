from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.mail import send_mail


def verify_channel():
    if not (settings.EMAIL_HOST and settings.DEFAULT_FROM_EMAIL and settings.EMAIL_USE_TLS and
            settings.EMAIL_BACKEND in ("django.core.mail.backends.smtp.EmailBackend",
                                       "django.core.mail.backends.locmem.EmailBackend")):
        raise ImproperlyConfigured("Configure a private TLS delivery channel.")


def deliver(email, purpose, raw):
    verify_channel()
    action, duration = ("অ্যাকাউন্ট চালু", "২৪ ঘণ্টা") if purpose == "activate" else ("পাসওয়ার্ড রিসেট", "৩০ মিনিট")
    count = send_mail(f"Luminous Ideal School • {action}",
                      f"স্কুলের লগইন পেজে {action} করতে এই কোড ব্যবহার করুন।\n\n{raw}\n\n"
                      f"মেয়াদ {duration}। কাউকে কোডটি দেবেন না। অনুরোধ না করে থাকলে স্কুল অফিসকে জানান।",
                      settings.DEFAULT_FROM_EMAIL, [email])
    if count != 1:
        raise RuntimeError("Delivery did not complete.")
