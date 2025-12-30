from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Poll, PollOption, Vote, Comment, Leader

User = get_user_model()


class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            name='Test User',
            province='Test Province',
            city='Test City',
            email='test@example.com'
        )
    
    def test_user_creation(self):
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.name, 'Test User')
        self.assertFalse(self.user.is_admin)
    
    def test_user_string_representation(self):
        self.assertEqual(str(self.user), 'testuser - Test User')


class PollModelTest(TestCase):
    def setUp(self):
        self.poll = Poll.objects.create(
            title='Test Poll',
            description='This is a test poll',
            is_active=True
        )
        self.option1 = PollOption.objects.create(
            poll=self.poll,
            option_text='Option 1'
        )
        self.option2 = PollOption.objects.create(
            poll=self.poll,
            option_text='Option 2'
        )
    
    def test_poll_creation(self):
        self.assertEqual(self.poll.title, 'Test Poll')
        self.assertTrue(self.poll.is_active)
    
    def test_poll_options(self):
        self.assertEqual(self.poll.options.count(), 2)
    
    def test_poll_string_representation(self):
        self.assertEqual(str(self.poll), 'Test Poll')


class VoteModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='voter',
            password='testpass123',
            name='Voter',
            province='Province',
            city='City',
            email='voter@example.com'
        )
        self.poll = Poll.objects.create(
            title='Vote Test Poll',
            description='Testing votes'
        )
        self.option = PollOption.objects.create(
            poll=self.poll,
            option_text='Test Option'
        )
    
    def test_vote_creation(self):
        vote = Vote.objects.create(
            user=self.user,
            poll=self.poll,
            option=self.option
        )
        self.assertEqual(vote.user, self.user)
        self.assertEqual(vote.poll, self.poll)
        self.assertEqual(vote.option, self.option)
    
    def test_one_vote_per_user_per_poll(self):
        Vote.objects.create(
            user=self.user,
            poll=self.poll,
            option=self.option
        )
        # Attempting to create another vote should be prevented by unique_together
        with self.assertRaises(Exception):
            Vote.objects.create(
                user=self.user,
                poll=self.poll,
                option=self.option
            )


class LeaderModelTest(TestCase):
    def setUp(self):
        self.leader = Leader.objects.create(
            name='John Doe',
            party='Test Party',
            bio='Test biography',
            works='Test works'
        )
    
    def test_leader_creation(self):
        self.assertEqual(self.leader.name, 'John Doe')
        self.assertEqual(self.leader.party, 'Test Party')
    
    def test_leader_string_representation(self):
        self.assertEqual(str(self.leader), 'John Doe (Test Party)')
