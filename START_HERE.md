# ⚠️ IMPORTANT: How to Run This Application

## The Flask app has been removed!

This application now runs on **Django only**. The Flask version (`app.py`) has been deleted.

## ✅ Correct Way to Run

### Option 1: Use the Batch File (Windows)
Simply double-click: **`run_django.bat`**

### Option 2: Command Line
```bash
python manage.py runserver 8080
```

## ❌ DO NOT Run These Commands
```bash
python app.py          # ❌ This file no longer exists
flask run              # ❌ Flask is not installed
```

## 🔧 First Time Setup

If this is your first time running the app:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup database
python manage.py migrate

# 3. Run the server
python manage.py runserver 8080
```

## 🌐 Access the Application

Once the server is running, open your browser:
- **Main App**: http://localhost:8080/
- **Admin Panel**: http://localhost:8080/admin/

## 🐛 If You See Flask Errors

If you're seeing Flask/Jinja2 errors like:
```
jinja2.exceptions.TemplateSyntaxError: Encountered unknown tag 'url'
```

This means you're trying to run Flask, which no longer exists. Follow these steps:

1. **Stop any running processes** (Ctrl+C in terminal)
2. **Close all terminals**
3. **Run the Django server**:
   ```bash
   python manage.py runserver 8080
   ```

## 📋 Quick Reference

| Task | Command |
|------|---------|
| Start server | `python manage.py runserver 8080` |
| Create admin user | `python manage.py createsuperuser` |
| Reset database | `python manage.py flush` |
| Apply migrations | `python manage.py migrate` |

## 📚 More Help

- **SETUP.md** - Detailed setup instructions
- **README.md** - Full documentation
- **requirements.txt** - Dependencies list

## ✨ What Changed?

- ❌ Removed: Flask (`app.py`)
- ✅ Added: Django (full project structure)
- ✅ Same UI: Templates look identical
- ✅ Same features: All functionality preserved

---

**Remember**: Always use `python manage.py runserver 8080` to start the application!
