from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    Includes additional fields: name, province, city, and is_admin flag.
    """
    name = models.CharField(max_length=200, validators=[MinLengthValidator(2)])
    province = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    is_admin = models.BooleanField(default=False, help_text='Designates whether this user has admin privileges.')
    
    def __str__(self):
        return f"{self.username} - {self.name}"
    
    class Meta:
        db_table = 'user'
        verbose_name = 'User'
        verbose_name_plural = 'Users'


class Leader(models.Model):
    """
    Political Leader model storing information about political figures.
    """
    name = models.CharField(max_length=200)
    party = models.CharField(max_length=200)
    bio = models.TextField(help_text='Biography of the leader')
    image_url = models.ImageField(upload_to='leaders/', blank=True, null=True, help_text='Upload leader image')
    works = models.TextField(help_text='Past works and achievements')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.party})"
    
    class Meta:
        db_table = 'leader'
        verbose_name = 'Political Leader'
        verbose_name_plural = 'Political Leaders'
        ordering = ['name']


class Poll(models.Model):
    """
    Poll model representing a poll created by administrators.
    """
    title = models.CharField(max_length=300)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True, help_text='Is this poll currently active?')
    
    def __str__(self):
        return self.title
    
    def total_votes(self):
        """Returns the total number of votes for this poll."""
        return self.vote_set.count()
    
    class Meta:
        db_table = 'polls'
        verbose_name = 'Poll'
        verbose_name_plural = 'Polls'
        ordering = ['-created_at']


class PollOption(models.Model):
    """
    Poll options for each poll.
    """
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=300)
    
    def __str__(self):
        return f"{self.poll.title} - {self.option_text}"
    
    def vote_count(self):
        """Returns the number of votes for this option."""
        return self.vote_set.count()
    
    def vote_percentage(self):
        """Returns the percentage of votes for this option."""
        total = self.poll.total_votes()
        if total == 0:
            return 0
        return round((self.vote_count() / total) * 100, 2)
    
    class Meta:
        db_table = 'poll_options'
        verbose_name = 'Poll Option'
        verbose_name_plural = 'Poll Options'
        unique_together = ('poll', 'option_text')


class Vote(models.Model):
    """
    Vote model tracking user votes on polls.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE)
    option = models.ForeignKey(PollOption, on_delete=models.CASCADE)
    voted_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} voted on {self.poll.title}"
    
    class Meta:
        db_table = 'vote'
        verbose_name = 'Vote'
        verbose_name_plural = 'Votes'
        unique_together = ('user', 'poll')  # One vote per user per poll
        ordering = ['-voted_at']


class Comment(models.Model):
    """
    Comment model for poll discussions.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='comments')
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} commented on {self.poll.title}"
    
    class Meta:
        db_table = 'comment'
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'
        ordering = ['-created_at']
