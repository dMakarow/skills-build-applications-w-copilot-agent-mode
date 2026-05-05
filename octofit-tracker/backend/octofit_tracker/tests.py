from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Team, Activity, Leaderboard, Workout

User = get_user_model()

class BasicModelTests(TestCase):
    def test_team_creation(self):
        team = Team.objects.create(name='Test Team')
        self.assertEqual(str(team), 'Test Team')

    def test_activity_creation(self):
        activity = Activity.objects.create(user='test', type='run', duration=10)
        self.assertEqual(str(activity), 'test - run')

    def test_leaderboard_creation(self):
        lb = Leaderboard.objects.create(team='Test', points=100)
        self.assertEqual(str(lb), 'Test: 100')

    def test_workout_creation(self):
        workout = Workout.objects.create(name='Test Workout', difficulty='Easy')
        self.assertEqual(str(workout), 'Test Workout')
