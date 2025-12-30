from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count
from .models import Poll, PollOption, Vote, Comment, Leader, User
from .forms import UserRegistrationForm, CommentForm


def is_admin(user):
    """Check if user is an admin."""
    return user.is_authenticated and user.is_admin


def home(request):
    """Home page redirects to polls list."""
    return redirect('polls_list')


def register(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect('polls_list')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Citizen Polling.')
            return redirect('polls_list')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'polls/register.html', {'form': form})


def user_login(request):
    """User login view."""
    if request.user.is_authenticated:
        return redirect('polls_list')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.name}!')
            return redirect('polls_list')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'polls/login.html')


def user_logout(request):
    """User logout view."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required
def polls_list(request):
    """Display all active polls."""
    polls = Poll.objects.filter(is_active=True).annotate(
        vote_count=Count('vote')
    ).order_by('-created_at')
    
    # Check which polls the user has already voted on
    user_votes = Vote.objects.filter(user=request.user).values_list('poll_id', flat=True)
    
    context = {
        'polls': polls,
        'user_votes': list(user_votes),
    }
    return render(request, 'polls/polls_list.html', context)


@login_required
def poll_detail(request, poll_id):
    """Display poll details, voting, and discussion."""
    poll = get_object_or_404(Poll, pk=poll_id, is_active=True)
    
    # Check if user has already voted
    user_vote = Vote.objects.filter(user=request.user, poll=poll).first()
    
    # Get poll options with vote counts
    options = poll.options.all()
    
    # Get comments
    comments = poll.comments.all().order_by('-created_at')
    
    # Handle voting
    if request.method == 'POST' and 'vote' in request.POST:
        if user_vote:
            messages.warning(request, 'You have already voted on this poll.')
        else:
            option_id = request.POST.get('option')
            if option_id:
                option = get_object_or_404(PollOption, pk=option_id, poll=poll)
                Vote.objects.create(user=request.user, poll=poll, option=option)
                messages.success(request, 'Your vote has been recorded!')
                return redirect('poll_detail', poll_id=poll.id)
    
    # Handle comments
    if request.method == 'POST' and 'comment' in request.POST:
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.user = request.user
            comment.poll = poll
            comment.save()
            messages.success(request, 'Your comment has been added!')
            return redirect('poll_detail', poll_id=poll.id)
    else:
        comment_form = CommentForm()
    
    context = {
        'poll': poll,
        'options': options,
        'user_vote': user_vote,
        'comments': comments,
        'comment_form': comment_form,
        'total_votes': poll.total_votes(),
    }
    return render(request, 'polls/poll_detail.html', context)


@login_required
def leaders_list(request):
    """Display all political leaders."""
    leaders = Leader.objects.all().order_by('name')
    return render(request, 'polls/leaders_list.html', {'leaders': leaders})


@login_required
def leader_detail(request, leader_id):
    """Display detailed information about a political leader."""
    leader = get_object_or_404(Leader, pk=leader_id)
    return render(request, 'polls/leader_detail.html', {'leader': leader})


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard with statistics and management links."""
    total_polls = Poll.objects.count()
    active_polls = Poll.objects.filter(is_active=True).count()
    total_votes = Vote.objects.count()
    total_users = User.objects.count()
    total_comments = Comment.objects.count()
    total_leaders = Leader.objects.count()
    
    # Recent activity
    recent_votes = Vote.objects.select_related('user', 'poll', 'option').order_by('-voted_at')[:10]
    recent_comments = Comment.objects.select_related('user', 'poll').order_by('-created_at')[:10]
    
    # Most active polls
    popular_polls = Poll.objects.annotate(
        vote_count=Count('vote')
    ).order_by('-vote_count')[:5]
    
    context = {
        'total_polls': total_polls,
        'active_polls': active_polls,
        'total_votes': total_votes,
        'total_users': total_users,
        'total_comments': total_comments,
        'total_leaders': total_leaders,
        'recent_votes': recent_votes,
        'recent_comments': recent_comments,
        'popular_polls': popular_polls,
    }
    return render(request, 'polls/admin_dashboard.html', context)
