from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count
from django.http import JsonResponse
from .models import Poll, PollOption, Vote, Comment, Leader, User, Reaction, LeaderVote, LeaderReview, News
from .forms import UserRegistrationForm, CommentForm, PollCreationForm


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
    """Display all active polls with pagination for infinite scroll."""
    page = int(request.GET.get('page', 1))
    page_size = 5  # Load 5 polls at a time
    
    start = (page - 1) * page_size
    end = start + page_size
    
    polls = Poll.objects.filter(is_active=True).annotate(
        vote_count=Count('vote')
    ).order_by('-created_at')[start:end]
    
    # Check which polls the user has already voted on
    user_votes = Vote.objects.filter(user=request.user).values_list('poll_id', flat=True)
    
    # Get user reactions for loaded polls
    poll_ids = [poll.id for poll in polls]
    user_reactions = Reaction.objects.filter(user=request.user, poll_id__in=poll_ids).values('poll_id', 'reaction_type')
    user_reactions_dict = {r['poll_id']: r['reaction_type'] for r in user_reactions}
    
    # Get reaction counts for each poll
    from django.db.models import Q
    polls_data = []
    for poll in polls:
        reaction_counts = Reaction.objects.filter(poll=poll).values('reaction_type').annotate(count=Count('id'))
        reaction_counts_dict = {r['reaction_type']: r['count'] for r in reaction_counts}
        
        polls_data.append({
            'poll': poll,
            'user_reaction': user_reactions_dict.get(poll.id),
            'reaction_counts': reaction_counts_dict,
            'total_reactions': sum(reaction_counts_dict.values())
        })
    
    # Check if there are more polls
    total_polls = Poll.objects.filter(is_active=True).count()
    has_more = end < total_polls
    
    # If AJAX request, return JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        from django.template.loader import render_to_string
        html = render_to_string('polls/poll_card.html', {
            'polls_data': polls_data,
            'user_votes': list(user_votes),
        })
        return JsonResponse({
            'html': html,
            'has_more': has_more
        })
    
    context = {
        'polls_data': polls_data,
        'user_votes': list(user_votes),
        'has_more': has_more,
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
    
    # Get only top-level comments (no parent)
    comments = poll.comments.filter(parent_comment=None).order_by('-created_at')
    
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
    
    # Handle comments and replies
    if request.method == 'POST' and 'comment' in request.POST:
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.user = request.user
            comment.poll = poll
            
            # Check if this is a reply
            parent_id = request.POST.get('parent_comment_id')
            if parent_id:
                parent_comment = get_object_or_404(Comment, pk=parent_id, poll=poll)
                comment.parent_comment = parent_comment
            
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
    """Display detailed information about a political leader with voting and reviews."""
    leader = get_object_or_404(Leader, pk=leader_id)
    
    # Get vote counts
    upvotes = LeaderVote.objects.filter(leader=leader, vote_type='upvote').count()
    downvotes = LeaderVote.objects.filter(leader=leader, vote_type='downvote').count()
    
    # Get user's vote
    user_vote = LeaderVote.objects.filter(user=request.user, leader=leader).first()
    
    # Handle voting
    if request.method == 'POST' and 'vote' in request.POST:
        vote_type = request.POST.get('vote_type')
        
        if user_vote:
            if user_vote.vote_type == vote_type:
                # Remove vote if same type
                user_vote.delete()
                messages.success(request, 'Your vote has been removed.')
            else:
                # Change vote type
                user_vote.vote_type = vote_type
                user_vote.save()
                messages.success(request, 'Your vote has been updated!')
        else:
            # Create new vote
            LeaderVote.objects.create(user=request.user, leader=leader, vote_type=vote_type)
            messages.success(request, 'Your vote has been recorded!')
        
        return redirect('leader_detail', leader_id=leader.id)
    
    # Handle reviews
    if request.method == 'POST' and 'review' in request.POST:
        review_text = request.POST.get('review_text')
        parent_id = request.POST.get('parent_review_id')
        
        if review_text:
            review = LeaderReview(user=request.user, leader=leader, review_text=review_text)
            
            if parent_id:
                parent_review = get_object_or_404(LeaderReview, pk=parent_id, leader=leader)
                review.parent_review = parent_review
            
            review.save()
            messages.success(request, 'Your review has been posted!')
            return redirect('leader_detail', leader_id=leader.id)
    
    # Get only top-level reviews
    reviews = leader.reviews.filter(parent_review=None).order_by('-created_at')
    
    # Recalculate vote counts after potential changes
    upvotes = LeaderVote.objects.filter(leader=leader, vote_type='upvote').count()
    downvotes = LeaderVote.objects.filter(leader=leader, vote_type='downvote').count()
    user_vote = LeaderVote.objects.filter(user=request.user, leader=leader).first()
    
    # Get polls that tagged this leader
    tagged_polls = leader.tagged_polls.filter(is_active=True).annotate(
        vote_count=Count('vote')
    ).order_by('-created_at')
    
    context = {
        'leader': leader,
        'upvotes': upvotes,
        'downvotes': downvotes,
        'user_vote': user_vote,
        'reviews': reviews,
        'total_reviews': leader.reviews.count(),
        'tagged_polls': tagged_polls,
    }
    return render(request, 'polls/leader_detail.html', context)


@login_required
def poll_results(request, poll_id):
    """Display poll results with bar graph visualization."""
    poll = get_object_or_404(Poll, pk=poll_id)
    
    # Get all options with vote counts
    options = poll.options.all()
    
    # Calculate statistics
    total_votes = poll.total_votes()
    
    # Prepare data for visualization
    results_data = []
    max_votes = 0
    
    for option in options:
        votes = option.vote_count()
        percentage = option.vote_percentage()
        
        results_data.append({
            'option': option,
            'votes': votes,
            'percentage': percentage
        })
        
        if votes > max_votes:
            max_votes = votes
    
    # Sort results by vote count (descending) - highest votes first
    results_data.sort(key=lambda x: x['votes'], reverse=True)
    
    # Check if user has voted
    user_vote = None
    if request.user.is_authenticated:
        user_vote = Vote.objects.filter(user=request.user, poll=poll).first()
    
    # Get vote distribution by location (top 10 cities)
    votes_by_city = Vote.objects.filter(poll=poll).values(
        'user__city', 'user__province'
    ).annotate(
        vote_count=Count('id')
    ).order_by('-vote_count')[:10]
    
    context = {
        'poll': poll,
        'results_data': results_data,
        'total_votes': total_votes,
        'max_votes': max_votes,
        'user_vote': user_vote,
        'votes_by_city': votes_by_city,
    }
    return render(request, 'polls/poll_results.html', context)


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


@login_required
def create_poll(request):
    """Allow users to create their own polls with optional image and leader tagging."""
    if request.method == 'POST':
        form = PollCreationForm(request.POST, request.FILES)
        if form.is_valid():
            poll = form.save(commit=False)
            poll.created_by = request.user
            poll.save()
            
            # Save tagged leaders (ManyToMany field)
            form.save_m2m()
            
            # Create poll options
            options = []
            for i in range(1, 6):
                option_text = form.cleaned_data.get(f'option{i}')
                if option_text:
                    options.append(PollOption(poll=poll, option_text=option_text))
            
            PollOption.objects.bulk_create(options)
            
            messages.success(request, 'Your poll has been created successfully!')
            return redirect('poll_detail', poll_id=poll.id)
    else:
        form = PollCreationForm()
    
    return render(request, 'polls/create_poll.html', {'form': form})


@login_required
def toggle_reaction(request, poll_id):
    """Toggle user reaction on a poll (AJAX endpoint)."""
    if request.method == 'POST':
        poll = get_object_or_404(Poll, pk=poll_id)
        reaction_type = request.POST.get('reaction_type')
        
        # Check if user already reacted
        existing_reaction = Reaction.objects.filter(user=request.user, poll=poll).first()
        
        if existing_reaction:
            if existing_reaction.reaction_type == reaction_type:
                # Remove reaction if same type
                existing_reaction.delete()
                action = 'removed'
            else:
                # Update to new reaction type
                existing_reaction.reaction_type = reaction_type
                existing_reaction.save()
                action = 'updated'
        else:
            # Create new reaction
            Reaction.objects.create(user=request.user, poll=poll, reaction_type=reaction_type)
            action = 'added'
        
        # Get updated reaction counts
        reaction_counts = Reaction.objects.filter(poll=poll).values('reaction_type').annotate(count=Count('id'))
        reaction_counts_dict = {r['reaction_type']: r['count'] for r in reaction_counts}
        total_reactions = sum(reaction_counts_dict.values())
        
        # Get user's current reaction
        user_reaction = Reaction.objects.filter(user=request.user, poll=poll).first()
        
        return JsonResponse({
            'success': True,
            'action': action,
            'reaction_counts': reaction_counts_dict,
            'total_reactions': total_reactions,
            'user_reaction': user_reaction.reaction_type if user_reaction else None
        })
    
    return JsonResponse({'success': False}, status=400)


@login_required
def news_list(request):
    """Display all political news with infinite scroll."""
    page = int(request.GET.get('page', 1))
    page_size = 5  # Load 5 news articles at a time
    
    start = (page - 1) * page_size
    end = start + page_size
    
    news_articles = News.objects.all().order_by('-created_at')[start:end]
    
    # Check if there are more articles
    total_news = News.objects.count()
    has_more = end < total_news
    
    # If AJAX request, return JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        from django.template.loader import render_to_string
        html = render_to_string('polls/news_card.html', {
            'news_articles': news_articles,
        })
        return JsonResponse({
            'html': html,
            'has_more': has_more
        })
    
    context = {
        'news_articles': news_articles,
        'has_more': has_more,
    }
    return render(request, 'polls/news_list.html', context)

