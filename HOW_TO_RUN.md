# 🚀 How to Run the Django Secure Vault

## ⚠️ IMPORTANT: Stop Flask First!

The error you're seeing is because **Flask is still running** from before. You need to:

### Step 1: Stop Flask Server
1. Find the terminal/command prompt window where Flask is running
2. Press `Ctrl + C` to stop it
3. Close that terminal window

### Step 2: Start Django Server

**Option A: Use the batch file (Easiest)**
```bash
run_django.bat
```

**Option B: Manual command**
```bash
python manage.py runserver 8080
```
### Step 3: Access the Application
Open your browser and go to:
```
http://127.0.0.1:8080
```

---

## ✅ What You Should See

When Django starts successfully, you'll see:
```
Starting Django Secure Vault Server...

Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
February 17, 2026 - XX:XX:XX
Django version 5.0.1, using settings 'secure_vault.settings'
Starting development server at http://127.0.0.1:8080/
Quit the server with CTRL-BREAK.
```

---

## 🔧 Troubleshooting

### Error: "Jinja was looking for the following tags"
- This means Flask is still running
- Stop Flask completely and start Django

### Error: "Port 8080 is already in use"
- Another server is using port 8080
- Stop all running servers first
- Or use a different port: `python manage.py runserver 8081`

### Error: "No module named 'django'"
- Install dependencies: `pip install -r requirements.txt`

---

## 📝 Quick Test Checklist

Once the server is running, test these features:

1. ✅ Register a new account
2. ✅ Login with your account
3. ✅ Setup master password
4. ✅ Add a password entry
5. ✅ View passwords (requires master password)
6. ✅ Add a note
7. ✅ View notes (requires master password)
8. ✅ Dashboard shows correct counts

---

## 🎯 Key Points

- **Flask is completely removed** - `app.py` no longer exists
- **Django is the only server** - Use `run_django.bat` or `python manage.py runserver 8080`
- **UI is identical** - All templates work the same way
- **Same encryption** - Fernet encryption is preserved
- **Same database** - SQLite database at `instance/secure_vault.db`

---

## 🆘 Still Having Issues?

Make sure:
1. No Flask server is running (check all terminal windows)
2. You're in the correct directory (`Pro` folder)
3. Python is installed and in PATH
4. Dependencies are installed: `pip install -r requirements.txt`
5. Database migrations are applied: `python manage.py migrate`
