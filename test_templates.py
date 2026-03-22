import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.dev')
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model
from django.urls import reverse, get_resolver

c = Client()
User = get_user_model()
u = User.objects.filter(is_superuser=True).first()
if u:
    c.force_login(u)

urls_to_test = []
resolver = get_resolver()

def extract_urls(urlpatterns, prefix=''):
    for url_pattern in urlpatterns:
        if hasattr(url_pattern, 'url_patterns'): # Include
            ns = url_pattern.namespace
            # print(f"Checking namespace: {ns}")
            extract_urls(url_pattern.url_patterns, ns + ':' if ns else '')
        elif hasattr(url_pattern, 'name') and url_pattern.name:
            try:
                # We skip URLs with arguments (like <int:pk>) for this simple test
                url_name = f"{prefix}{url_pattern.name}"
                if '<' not in str(url_pattern.pattern):
                    url = reverse(url_name)
                    urls_to_test.append((url_name, url))
            except Exception as e:
                pass

extract_urls(resolver.url_patterns)

errors = []
print(f"Testing {len(urls_to_test)} URLs...")
for name, url in urls_to_test:
    try:
        res = c.get(url)
        if res.status_code >= 400:
            errors.append(f"ERROR {res.status_code} on {name} ({url})")
            if res.status_code == 500:
                # For 500, let's try to get the exception from the context if it's there
                # Or just print that it failed
                pass
    except Exception as e:
        errors.append(f"EXCEPTION on {name} ({url}): {type(e).__name__} - {str(e)}")

for e in errors:
    print(e)

if not errors:
    print("All tested URLs returned 200 OK.")
