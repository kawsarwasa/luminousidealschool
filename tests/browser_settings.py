"""Run the layout comparisons on a loopback-only test server."""
from luminousidealschool.settings import *  # noqa: F403

DEBUG = True
ROOT_URLCONF = "tests.browser_urls"
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
SECURE_SSL_REDIRECT = False
