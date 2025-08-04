from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from core.models import SearchHistory
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Create demo data for admin dashboard'

    def handle(self, *args, **options):
        self.stdout.write('Creating demo data...')
        
        # Create demo users if they don't exist
        users_data = [
            {'email': 'admin@socialdetective.com', 'role': 'admin', 'password': 'admin123'},
            {'email': 'investigator1@socialdetective.com', 'role': 'investigator', 'password': 'investigator123'},
            {'email': 'investigator2@socialdetective.com', 'role': 'investigator', 'password': 'investigator123'},
            {'email': 'viewer1@socialdetective.com', 'role': 'viewer', 'password': 'viewer123'},
        ]
        
        created_users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                email=user_data['email'],
                defaults={
                    'role': user_data['role'],
                    'is_active': True,
                    'is_staff': user_data['role'] == 'admin'
                }
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                self.stdout.write(f'Created user: {user.email} ({user.role})')
            else:
                self.stdout.write(f'User already exists: {user.email}')
            created_users.append(user)
        
        # Create demo search logs
        search_queries = [
            'malaysia election',
            'hate speech',
            'cyberbullying',
            'fake news',
            'election fraud',
            'social media threats',
            'online harassment',
            'political misinformation',
            'covid misinformation',
            'vaccine hesitancy'
        ]
        
        # Clear existing search logs
        SearchHistory.objects.all().delete()
        
        # Create search logs for the past 30 days
        for i in range(50):  # Create 50 search logs
            user = random.choice(created_users)
            query = random.choice(search_queries)
            timestamp = timezone.now() - timedelta(
                days=random.randint(0, 30),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            
            SearchHistory.objects.create(
                user=user,
                query=query,
                results_count=random.randint(0, 100),
                timestamp=timestamp,
                filters={'platform': random.choice(['twitter', 'instagram', 'facebook'])}
            )
        
        self.stdout.write(self.style.SUCCESS('Successfully created demo data!'))
        self.stdout.write('Demo users:')
        for user in created_users:
            self.stdout.write(f'  - {user.email} (password: {user_data["password"] if user_data["email"] == user.email else "check above"})')
        self.stdout.write('Created 50 search logs for the past 30 days') 