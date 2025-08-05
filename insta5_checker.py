import requests
import random
import string
import time

# توليد يوزر عشوائي خماسي
def generate_username():
    return ''.join(random.choices(string.ascii_lowercase + string.digits + '._', k=5))

# فحص توفر اليوزر
def check_username(username):
    url = f"https://www.instagram.com/{username}/"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    return response.status_code == 404  # متاح إذا 404

# الفحص المستمر
while True:
    user = generate_username()
    if check_username(user):
        print(f"[✅ Available] --> {user}")
    else:
        print(f"[❌ Taken] --> {user}")
    time.sleep(1)
