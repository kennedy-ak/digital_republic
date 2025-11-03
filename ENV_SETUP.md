# Environment Variables Setup - Digital Republic

## ✅ .env File Created!

Your sensitive credentials are now stored securely in the `.env` file instead of being hardcoded in settings.py.

---

## 📁 Files Created/Updated

### 1. `.env` - Your actual environment variables (NEVER COMMIT THIS!)
Located at: `digital_republic/.env`

Contains:
```env
DEBUG=True
SECRET_KEY=django-insecure-!f(x++!$zt67t5rw2b77gr74_oy13tbx3#&&c8l=cd^f+g5jx9
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=kennedyakogokweku@gmail.com
EMAIL_HOST_PASSWORD=zbdnkzodeoxmgkvj
DEFAULT_FROM_EMAIL=kennedyakogokweku@gmail.com
```

### 2. `.env.example` - Template for other developers
Located at: `digital_republic/.env.example`

This file shows what environment variables are needed but doesn't contain real values.

### 3. `.gitignore` - Updated to ignore sensitive files
Now includes:
- `.env` files
- Database files
- Media files
- IDE files
- Python cache

---

## 🔐 Security Improvements

### Before (❌ Insecure):
```python
EMAIL_HOST_USER = 'kennedyakogokweku@gmail.com'
EMAIL_HOST_PASSWORD = 'zbdnkzodeoxmgkvj'
```
- Credentials visible in code
- Would be committed to Git
- Anyone with access sees passwords

### After (✅ Secure):
```python
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')
```
- Credentials in `.env` file
- `.env` is in `.gitignore`
- Passwords stay private

---

## 📦 New Package Added

**python-decouple** - For reading environment variables
```bash
pip install python-decouple
```

Already added to `requirements.txt`

---

## 🚀 How It Works

1. **Django starts** → Settings.py runs
2. **Settings imports** → `from decouple import config`
3. **Config reads** → `.env` file in project root
4. **Variables loaded** → Used throughout the application

---

## 🧪 Testing

Your application should work exactly as before, but now it's more secure!

**Test that everything works:**
```bash
# 1. Make sure decouple is installed
pip install -r requirements.txt

# 2. Run the server
python manage.py runserver

# 3. Test email (subscribe to newsletter)
# Visit: http://127.0.0.1:8002/
# Subscribe with an email
# Check if welcome email arrives
```

---

## 🌐 For Production/Deployment

When deploying to a server (like Heroku, DigitalOcean, etc.):

### Option 1: Set Environment Variables Directly
Most hosting platforms let you set environment variables in their dashboard:
- Heroku: Config Vars
- DigitalOcean: Environment Variables
- AWS: Systems Manager Parameter Store

### Option 2: Create .env on Server
```bash
# SSH into your server
ssh user@your-server.com

# Navigate to project
cd /path/to/digital_republic

# Create .env file
nano .env

# Paste your variables
DEBUG=False
SECRET_KEY=new-super-secret-key-for-production
EMAIL_HOST_USER=kennedyakogokweku@gmail.com
EMAIL_HOST_PASSWORD=zbdnkzodeoxmgkvj
# ... etc

# Save and exit (Ctrl+X, Y, Enter)
```

---

## ⚠️ Important Notes

### DO:
- ✅ Keep `.env` file private
- ✅ Use different SECRET_KEY in production
- ✅ Set DEBUG=False in production
- ✅ Share `.env.example` with team members
- ✅ Backup your `.env` file securely

### DON'T:
- ❌ Commit `.env` to Git (it's in .gitignore)
- ❌ Share `.env` publicly
- ❌ Use the same SECRET_KEY everywhere
- ❌ Leave DEBUG=True in production

---

## 🔄 For Team Members

If someone clones your repository:

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Fill in their own values:
   ```env
   EMAIL_HOST_USER=their-email@gmail.com
   EMAIL_HOST_PASSWORD=their-app-password
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the project:
   ```bash
   python manage.py runserver
   ```

---

## 📝 Environment Variables Explained

| Variable | Description | Example |
|----------|-------------|---------|
| `DEBUG` | Enable/disable debug mode | `True` or `False` |
| `SECRET_KEY` | Django secret key | Long random string |
| `EMAIL_HOST` | SMTP server address | `smtp.gmail.com` |
| `EMAIL_PORT` | SMTP port | `587` |
| `EMAIL_USE_TLS` | Use TLS encryption | `True` |
| `EMAIL_HOST_USER` | Email account username | `your-email@gmail.com` |
| `EMAIL_HOST_PASSWORD` | Email account password | Gmail app password |
| `DEFAULT_FROM_EMAIL` | Sender email address | `your-email@gmail.com` |

---

## 🎉 You're All Set!

Your credentials are now secure and your project is ready for:
- ✅ Version control (Git)
- ✅ Team collaboration
- ✅ Production deployment
- ✅ Environment-specific configurations

**Your email system will continue to work exactly as before, but now it's more secure!** 🔐
