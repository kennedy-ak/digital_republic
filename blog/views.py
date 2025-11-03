from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Post, Like, Newsletter
from .forms import UserRegistrationForm, UserLoginForm, PostForm


# Authentication Views
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Digital Republic.')
            return redirect('home')
    else:
        form = UserRegistrationForm()

    return render(request, 'blog/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
    else:
        form = UserLoginForm()

    return render(request, 'blog/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('home')


# Post Views
def home_view(request):
    category = request.GET.get('category')

    posts = Post.objects.filter(status='published')

    # Filter by category if provided
    if category and category != 'all':
        posts = posts.filter(category=category)

    posts = posts.annotate(
        like_count=Count('likes')
    ).select_related('author')

    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Get all categories for filter buttons
    categories = Post.CATEGORY_CHOICES

    return render(request, 'blog/home.html', {
        'page_obj': page_obj,
        'categories': categories,
        'selected_category': category or 'all'
    })


def post_detail_view(request, slug):
    post = get_object_or_404(Post.objects.select_related('author'), slug=slug)

    # Check if user has liked the post
    user_has_liked = False
    if request.user.is_authenticated:
        user_has_liked = Like.objects.filter(post=post, user=request.user).exists()

    # Get like count
    like_count = post.likes.count()

    context = {
        'post': post,
        'user_has_liked': user_has_liked,
        'like_count': like_count,
    }

    return render(request, 'blog/post_detail.html', context)


@login_required
def post_create_view(request):
    # Check if user is approved
    if not request.user.profile.is_approved:
        messages.error(request, 'Your account is pending approval. Please wait for admin approval to create posts.')
        return redirect('home')

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('post_detail', slug=post.slug)
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Create Post'})


@login_required
def post_edit_view(request, slug):
    post = get_object_or_404(Post, slug=slug)

    # Check if user is the author
    if post.author != request.user:
        messages.error(request, 'You do not have permission to edit this post.')
        return redirect('post_detail', slug=slug)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Edit Post', 'post': post})


@login_required
def post_delete_view(request, slug):
    post = get_object_or_404(Post, slug=slug)

    # Check if user is the author
    if post.author != request.user:
        messages.error(request, 'You do not have permission to delete this post.')
        return redirect('post_detail', slug=slug)

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully!')
        return redirect('home')

    return render(request, 'blog/post_confirm_delete.html', {'post': post})


# Search View
def search_view(request):
    query = request.GET.get('q', '')
    results = []

    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query),
            status='published'
        ).annotate(
            like_count=Count('likes')
        ).select_related('author')

    paginator = Paginator(results, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
        'result_count': results.count() if results else 0,
    }

    return render(request, 'blog/search_results.html', context)


# Like Views
@login_required
@require_POST
def like_toggle_view(request, slug):
    post = get_object_or_404(Post, slug=slug)
    like, created = Like.objects.get_or_create(post=post, user=request.user)

    if not created:
        # Unlike
        like.delete()
        liked = False
    else:
        # Like
        liked = True

    like_count = post.likes.count()

    # Return JSON response for AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'like_count': like_count
        })

    return redirect('post_detail', slug=slug)


# User Profile Views
def user_profile_view(request, username):
    from django.contrib.auth.models import User
    user = get_object_or_404(User, username=username)

    posts = Post.objects.filter(author=user, status='published').annotate(
        like_count=Count('likes')
    ).order_by('-created_at')

    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'profile_user': user,
        'page_obj': page_obj,
        'post_count': posts.count(),
    }

    return render(request, 'blog/user_profile.html', context)


@login_required
def user_dashboard_view(request):
    posts = Post.objects.filter(author=request.user).annotate(
        like_count=Count('likes')
    )

    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'total_posts': posts.count(),
        'published_posts': posts.filter(status='published').count(),
        'draft_posts': posts.filter(status='draft').count(),
    }

    return render(request, 'blog/dashboard.html', context)


# Admin Dashboard Views
@login_required
def admin_dashboard_view(request):
    """Admin dashboard for managing users and content"""
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to access the admin dashboard.')
        return redirect('home')

    from .models import UserProfile

    pending_users = UserProfile.objects.filter(is_approved=False).select_related('user')
    approved_users = UserProfile.objects.filter(is_approved=True).select_related('user')
    total_posts = Post.objects.count()
    published_posts = Post.objects.filter(status='published').count()
    draft_posts = Post.objects.filter(status='draft').count()

    context = {
        'pending_users': pending_users,
        'pending_count': pending_users.count(),
        'approved_count': approved_users.count(),
        'total_posts': total_posts,
        'published_posts': published_posts,
        'draft_posts': draft_posts,
    }

    return render(request, 'blog/admin_dashboard.html', context)


@login_required
def approve_user_view(request, user_id):
    """Approve a user"""
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('home')

    from .models import UserProfile
    from django.contrib.auth.models import User

    user = get_object_or_404(User, id=user_id)
    profile = user.profile
    profile.is_approved = True
    profile.approved_at = timezone.now()
    profile.save()

    messages.success(request, f'User {user.username} has been approved.')
    return redirect('admin_dashboard')


@login_required
def unapprove_user_view(request, user_id):
    """Unapprove a user"""
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('home')

    from .models import UserProfile
    from django.contrib.auth.models import User

    user = get_object_or_404(User, id=user_id)
    profile = user.profile
    profile.is_approved = False
    profile.approved_at = None
    profile.save()

    messages.success(request, f'User {user.username} has been unapproved.')
    return redirect('admin_dashboard')


# Newsletter Views
@require_POST
def newsletter_subscribe_view(request):
    """Subscribe to newsletter"""
    from django.core.mail import send_mail

    email = request.POST.get('email', '').strip()

    if not email:
        messages.error(request, 'Please provide a valid email address.')
        return redirect('home')

    # Check if email already exists
    newsletter, created = Newsletter.objects.get_or_create(email=email)

    if created:
        # Send welcome email
        subject = 'Welcome to Digital Republic Newsletter!'
        message = f"""
Hello!

Thank you for subscribing to the Digital Republic newsletter! 🎉

You're now part of our tech community where developers, innovators, and tech enthusiasts share their knowledge and insights.

Here's what you can expect:
✅ Latest tech articles delivered to your inbox
✅ Insights from our community of writers
✅ Updates on new features and content

Stay tuned for our next article!

---
Digital Republic
Where Tech Enthusiasts Share Knowledge

To unsubscribe at any time, visit: https://blog.digitalrepublic.space/newsletter/unsubscribe/{email}/
"""
        try:
            send_mail(
                subject,
                message,
                'Digital Republic <kennedyakogokweku@gmail.com>',
                [email],
                fail_silently=False,
            )
            messages.success(request, f'Successfully subscribed! Check your email for a welcome message.')
        except Exception as e:
            print(f"Error sending welcome email: {e}")
            messages.success(request, f'Successfully subscribed to our newsletter! Welcome aboard.')
    else:
        if newsletter.is_active:
            messages.info(request, 'This email is already subscribed to our newsletter.')
        else:
            # Reactivate subscription
            newsletter.is_active = True
            newsletter.unsubscribed_at = None
            newsletter.subscribed_at = timezone.now()
            newsletter.save()

            # Send reactivation email
            subject = 'Welcome Back to Digital Republic!'
            message = f"""
Hello!

Welcome back! Your subscription to Digital Republic newsletter has been reactivated.

You'll continue receiving the latest tech articles and insights from our community of writers.

Stay tuned!

---
Digital Republic
Where Tech Enthusiasts Share Knowledge

To unsubscribe, visit: https://blog.digitalrepublic.space/newsletter/unsubscribe/{email}/
"""
            try:
                send_mail(
                    subject,
                    message,
                    'Digital Republic <kennedyakogokweku@gmail.com>',
                    [email],
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error sending reactivation email: {e}")

            messages.success(request, 'Welcome back! Your subscription has been reactivated.')

    return redirect('home')


def newsletter_unsubscribe_view(request, email):
    """Unsubscribe from newsletter"""
    newsletter = get_object_or_404(Newsletter, email=email)

    if request.method == 'POST':
        newsletter.is_active = False
        newsletter.unsubscribed_at = timezone.now()
        newsletter.save()
        messages.success(request, 'You have been unsubscribed from our newsletter.')
        return redirect('home')

    return render(request, 'blog/newsletter_unsubscribe.html', {'newsletter': newsletter})
