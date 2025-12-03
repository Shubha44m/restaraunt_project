import os
import django
from django.db.models import Count

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant.settings')
django.setup()

from users.models import CustomUser

def clean_duplicates():
    # Find emails with duplicates
    duplicates = CustomUser.objects.values('email').annotate(count=Count('id')).filter(count__gt=1)
    
    for entry in duplicates:
        email = entry['email']
        print(f"Processing duplicates for email: {email}")
        
        users = CustomUser.objects.filter(email=email).order_by('-date_joined')
        
        # Keep the most recent one, delete others
        keep_user = users.first()
        for user in users[1:]:
            print(f"Deleting duplicate user: {user.username} (ID: {user.id})")
            user.delete()
            
        print(f"Kept user: {keep_user.username} (ID: {keep_user.id})")

if __name__ == '__main__':
    clean_duplicates()
