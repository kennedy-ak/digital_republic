from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mass_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from .models import Post, Newsletter


@receiver(post_save, sender=Post)
def send_newsletter_on_publish(sender, instance, created, **kwargs):
    """Send newsletter emails when a post is published"""

    # Only send if post status is published
    # Check if it's newly created and published, or status changed to published
    if instance.status == 'published':
        # Get all active newsletter subscribers
        subscribers = Newsletter.objects.filter(is_active=True)

        if subscribers.exists():
            # Prepare email data
            subject = f"New Article: {instance.title}"

            # Create plain text message
            message = f"""
Hello,

A new article has been published on Digital Republic!

Title: {instance.title}
Author: {instance.author.username}
Category: {instance.get_category_display()}

{instance.get_excerpt(200)}

Read the full article at: https://blog.digitalrepublic.space/post/{instance.slug}/

---
Digital Republic - Where Tech Enthusiasts Share Knowledge

To unsubscribe, visit: https://blog.digitalrepublic.space/newsletter/unsubscribe/{{email}}/
"""

            # Prepare mass email (tuple of subject, message, from_email, recipient_list)
            email_messages = []
            for subscriber in subscribers:
                email_messages.append((
                    subject,
                    message.replace('{{email}}', subscriber.email),
                    'Digital Republic <kennedyakogokweku@gmail.com>',
                    [subscriber.email]
                ))

            # Send emails in batches to avoid overwhelming the server
            try:
                send_mass_mail(email_messages, fail_silently=False)
                print(f"✅ Newsletter sent to {len(email_messages)} subscribers for post: {instance.title}")
            except Exception as e:
                print(f"❌ Error sending newsletter: {e}")
