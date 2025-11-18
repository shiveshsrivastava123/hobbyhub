from django.test import TestCase
from django.contrib.auth.models import User
from .models import HobbyGroup, Event

class HobbyHubTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.group = HobbyGroup.objects.create(name='Test Group', description='A test', creator=self.user)

    def test_group_creation(self):
        self.assertEqual(self.group.name, 'Test Group')

    def test_event_creation(self):
        event = Event.objects.create(title='Test Event', description='Desc', date='2023-12-01 10:00:00', group=self.group, organizer=self.user)
        self.assertEqual(event.title, 'Test Event')