# Setup Guide - Secure Vault (Django)

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django 4.2.7
- cryptography 41.0.4

### Step 2: Initialize Database

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates the SQLite database with all necessary tables.

### Step 3: (Optional) Create Admin User

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account for accessing `/admin/`.

### Step 4: Run the Server

```bash
python manage.py runserver 8080
```

Or on Windows, simply double-click: `run_django.bat`

### Step 5: Access the Application

Open your browser and navigate to:
- **Main Application**: http://localhost:8080/
- **Admin Panel**: http://localhost:8080/admin/ (if superuser created)

## First Time Usage

1. **Register**: Click "Register" and create your account
2. **Login**: Sign in with your credentials
3. **Setup Master Password**: You'll be prompted to set this up before accessing passwords/notes
4. **Start Using**: Add passwords and notes securely!

## Project Structure

```
Pro/
├── manage.py                 # Django management command
├── requirements.txt          # Python dependencies
├── run_django.bat           # Quick start script (Windows)
├── .gitignore               # Git ignore rules
├── secret.key               # Encryption key (auto-generated)
│
├── secure_vault/            # Django project configuration
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI config
│   └── asgi.py              # ASGI config
│
├── vault/                   # Main application
│   ├── __init__.py
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── urls.py              # App URL patterns
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App configuration
│   ├── utils.py             # Encryption utilities
│   └── migrations/          # Database migrations
│
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Landing page
│   ├── register.html       # Registration
│   ├── login.html          # Login
│   ├── dashboard.html      # Dashboard
│   ├── passwords.html      # Password manager
│   ├── add_password.html   # Add password
│   ├── notes.html          # Notes manager
│   ├── add_note.html       # Add note
│   ├── view_note.html      # View note
│   ├── edit_note.html      # Edit note
│   ├── setup_master_password.html
│   └── change_master_password.html
│
├── instance/                # Database directory
│   └── secure_vault.db     # SQLite database (created after migration)
│
└── static/                  # Static files directory
```

## Configuration

### Database
- **Type**: SQLite
- **Location**: `instance/secure_vault.db`
- **Auto-created**: Yes (after running migrations)

### Encryption
- **Algorithm**: Fernet (AES-256)
- **Key Location**: `secret.key` (auto-generated on first run)
- **Key Format**: Base64-encoded 32-byte key

### Security
- **Password Hashing**: PBKDF2 with SHA256
- **Session Timeout**: 24 hours (configurable in settings.py)
- **Master Password Timeout**: 5 minutes
- **CSRF Protection**: Enabled on all forms

## Common Commands

### Development
```bash
# Run server
python manage.py runserver 8080

# Run on different port
python manage.py runserver 3000

# Run on all interfaces
python manage.py runserver 0.0.0.0:8080
```

### Database
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migrations
python manage.py showmigrations

# Reset database (WARNING: deletes all data)
python manage.py flush
```

### Admin
```bash
# Create superuser
python manage.py createsuperuser

# Change user password
python manage.py changepassword <username>
```

### Shell
```bash
# Open Django shell
python manage.py shell

# Example shell commands:
>>> from django.contrib.auth.models import User
>>> from vault.models import Password, Note
>>> User.objects.all()
>>> Password.objects.filter(user__username='admin')
```

## Environment Variables (Optional)

For production, set these environment variables:

```bash
# Secret key (generate a new one for production)
export DJANGO_SECRET_KEY='your-secret-key-here'

# Debug mode (set to False in production)
export DJANGO_DEBUG=False

# Allowed hosts
export DJANGO_ALLOWED_HOSTS='yourdomain.com,www.yourdomain.com'
```

## Troubleshooting

### Issue: "No module named 'django'"
**Solution**: Install Django
```bash
pip install Django==4.2.7
```

### Issue: "No such table: vault_password"
**Solution**: Run migrations
```bash
python manage.py migrate
```

### Issue: "Port 8080 is already in use"
**Solution**: Use a different port
```bash
python manage.py runserver 8081
```

### Issue: CSRF verification failed
**Solution**: 
1. Clear browser cookies
2. Ensure `{% csrf_token %}` is in forms
3. Check that CSRF middleware is enabled in settings.py

### Issue: Static files not loading
**Solution**: 
1. Create `static/` directory if it doesn't exist
2. Run `python manage.py collectstatic` (for production)

### Issue: Can't access admin panel
**Solution**: Create a superuser
```bash
python manage.py createsuperuser
```

## Security Best Practices

### Development
- ✅ Keep `DEBUG = True` for development
- ✅ Use `localhost` or `127.0.0.1`
- ✅ Keep `secret.key` secure (don't commit to git)

### Production
- ⚠️ Set `DEBUG = False`
- ⚠️ Use environment variables for secrets
- ⚠️ Configure `ALLOWED_HOSTS` properly
- ⚠️ Use HTTPS
- ⚠️ Use a production database (PostgreSQL, MySQL)
- ⚠️ Set up proper logging
- ⚠️ Use a production WSGI server (Gunicorn, uWSGI)
- ⚠️ Configure static file serving properly
- ⚠️ Regular backups of database and encryption key

## Backup & Restore

### Backup
```bash
# Backup database
python manage.py dumpdata > backup.json

# Backup encryption key
copy secret.key secret.key.backup

# Backup database file
copy instance\secure_vault.db instance\secure_vault.db.backup
```

### Restore
```bash
# Restore from JSON
python manage.py loaddata backup.json

# Restore encryption key
copy secret.key.backup secret.key

# Restore database file
copy instance\secure_vault.db.backup instance\secure_vault.db
```

## Updating

### Update Django
```bash
pip install --upgrade Django
```

### Update Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### After Updates
```bash
# Check for new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Check for issues
python manage.py check
```

## Testing

### Manual Testing
1. Register a new user
2. Login
3. Setup master password
4. Add a password
5. View the password (requires master password)
6. Add a note
7. View/edit the note
8. Test logout
9. Test admin panel

### Automated Testing (Future)
```bash
# Run tests (when implemented)
python manage.py test vault
```

## Support

For issues:
1. Check this guide
2. Review README.md
3. Check Django documentation: https://docs.djangoproject.com/
4. Review the code comments

## Next Steps

After setup:
1. ✅ Test all features
2. ✅ Customize settings if needed
3. ✅ Add more users
4. ✅ Explore the admin panel
5. ✅ Consider adding more features

Enjoy your secure vault! 🔐
