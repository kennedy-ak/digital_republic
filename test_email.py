"""
Test email configuration for Digital Republic
Run this script to test if email sending works
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digital_republic.settings')
django.setup()

from django.core.mail import send_mail

def test_email():
    """Test sending an email"""
    try:
        send_mail(
            'Digital Republic - Email Test',
            'This is a test email from Digital Republic. If you receive this, your email configuration is working correctly!',
            'Digital Republic <kennedyakogokweku@gmail.com>',
            ['kennedyakogokweku@gmail.com'],  # Send to yourself
            fail_silently=False,
        )
        print("SUCCESS: Test email sent successfully!")
        print("Check your inbox: kennedyakogokweku@gmail.com")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == '__main__':
    test_email()
