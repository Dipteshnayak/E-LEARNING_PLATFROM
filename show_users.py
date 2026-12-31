import django, os
os.environ['DJANGO_SETTINGS_MODULE'] = 'elearning.settings.development'
django.setup()
from apps.accounts.models import User

print('=== ALL USERS IN DATABASE ===')
print(f'Total users: {User.objects.count()}')
print()
for u in User.objects.all().order_by('date_joined'):
    fb = u.firebase_uid if u.firebase_uid else '(password-based account)'
    print(f'  ID       : {u.id}')
    print(f'  Username : {u.username}')
    print(f'  Email    : {u.email}')
    print(f'  Name     : {u.first_name} {u.last_name}')
    print(f'  Role     : {u.role}')
    print(f'  Firebase : {fb}')
    print(f'  Joined   : {u.date_joined.strftime("%Y-%m-%d %H:%M")}')
    print()

