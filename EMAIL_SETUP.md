# Email Configuration - Digital Republic

## ✅ Email System is Configured!

Your newsletter and email notification system is now fully set up and ready to use.

### Email Settings
- **Email Service**: Gmail SMTP
- **From Email**: kennedyakogokweku@gmail.com
- **Display Name**: Digital Republic

---

## 📧 How It Works

### 1. Newsletter Welcome Email
When someone subscribes to your newsletter:
- ✅ They receive an instant welcome email
- ✅ Email includes what to expect from the newsletter
- ✅ Includes unsubscribe link

**To test:**
1. Go to your homepage: http://127.0.0.1:8002/
2. Scroll to the newsletter section at the bottom
3. Enter an email and click "Subscribe"
4. Check that email inbox for the welcome message

---

### 2. New Post Notifications
When you publish a new post:
- ✅ All active newsletter subscribers receive an email
- ✅ Email includes post title, author, excerpt
- ✅ Direct link to read the full article
- ✅ Unsubscribe link in every email

**To test:**
1. Subscribe to your newsletter (use a test email)
2. Create and publish a new post
3. Check the subscriber's email inbox
4. Console will show: "✅ Newsletter sent to X subscribers"

---

### 3. Reactivation Email
When someone who previously unsubscribed re-subscribes:
- ✅ They receive a "Welcome Back" email
- ✅ Subscription is automatically reactivated

---

## 🧪 Testing the Email System

### Quick Test (Subscribe to Newsletter):
```bash
# Option 1: Through the website
1. Visit: http://127.0.0.1:8002/
2. Scroll to newsletter section
3. Enter: kennedyakogokweku@gmail.com (or any email)
4. Click "Subscribe"
5. Check inbox for welcome email

# Option 2: Run the test script
python test_email.py
```

### Full Test (New Post Email):
```bash
1. Subscribe an email to newsletter
2. Login as admin/approved writer
3. Create a new post
4. Set status to "Published"
5. Save the post
6. Check subscriber inbox for notification email
```

---

## 📊 Managing Subscribers

### Django Admin Interface:
1. Go to: http://127.0.0.1:8002/admin/
2. Navigate to "Newsletters"
3. View all subscribers
4. See who's active/inactive
5. Manually activate/deactivate subscriptions

### Admin Actions Available:
- Activate selected subscriptions
- Deactivate selected subscriptions
- View subscription dates
- See unsubscribe dates

---

## 🔧 Email Configuration Details

**File**: `digital_republic/settings.py`
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'kennedyakogokweku@gmail.com'
EMAIL_HOST_PASSWORD = 'zbdnkzodeoxmgkvj'  # App password
DEFAULT_FROM_EMAIL = 'Digital Republic <kennedyakogokweku@gmail.com>'
```

---

## 📝 Important Notes

### Gmail App Password
- You're using a Gmail App Password (zbdnkzodeoxmgkvj)
- This is secure and recommended for 2FA accounts
- Don't share this password publicly

### Email Limits
- Gmail free tier: ~500 emails/day
- For production with many subscribers, consider:
  - SendGrid (12,000 free emails/month)
  - Mailgun (5,000 free emails/month)
  - AWS SES (62,000 free emails/month)

### Testing Best Practices
1. Test with your own email first
2. Check spam folder if emails don't arrive
3. Monitor Django console for email sending logs
4. Check admin panel for subscriber list

---

## 🚀 Going Live

When deploying to production:

1. **Update URLs** in email templates:
   - Current: `https://blog.digitalrepublic.space/`
   - Files to update:
     - `blog/signals.py` (newsletter emails)
     - `blog/views.py` (welcome emails)

2. **Consider Email Service** for better deliverability:
   - SendGrid, Mailgun, or AWS SES
   - Better spam filtering
   - Email analytics
   - Higher sending limits

3. **Test on Production**:
   - Send test emails
   - Check deliverability
   - Monitor bounce rates

---

## 🎉 You're All Set!

Your email system is fully configured and ready to use. Go ahead and test it by subscribing to your newsletter!

**Questions or Issues?**
- Check Django console for error messages
- Verify Gmail app password is correct
- Ensure Gmail allows "Less secure app access" if needed
