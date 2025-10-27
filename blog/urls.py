from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home_view, name='home'),

    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Posts
    path('post/create/', views.post_create_view, name='post_create'),
    path('post/<slug:slug>/', views.post_detail_view, name='post_detail'),
    path('post/<slug:slug>/edit/', views.post_edit_view, name='post_edit'),
    path('post/<slug:slug>/delete/', views.post_delete_view, name='post_delete'),

    # Search
    path('search/', views.search_view, name='search'),

    # Comments
    path('post/<slug:slug>/comment/', views.comment_create_view, name='comment_create'),
    path('comment/<int:pk>/edit/', views.comment_edit_view, name='comment_edit'),
    path('comment/<int:pk>/delete/', views.comment_delete_view, name='comment_delete'),

    # Likes
    path('post/<slug:slug>/like/', views.like_toggle_view, name='like_toggle'),

    # User Profile
    path('user/<str:username>/', views.user_profile_view, name='user_profile'),
    path('dashboard/', views.user_dashboard_view, name='dashboard'),

    # Admin Dashboard
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin-dashboard/approve-user/<int:user_id>/', views.approve_user_view, name='approve_user'),
    path('admin-dashboard/unapprove-user/<int:user_id>/', views.unapprove_user_view, name='unapprove_user'),
]
