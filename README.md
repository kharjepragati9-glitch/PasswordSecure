# 🔒 Secure Vault - Professional Password Manager

A modern, feature-rich password manager built with Django, featuring breach detection, security analytics, and a browser extension.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2.7-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🎲 Password Generator with Strength Analyzer
- Advanced password generation (8-32 characters)
- Real-time strength analysis (0-100 score)
- Customizable options (uppercase, lowercase, numbers, special characters)
- Visual strength meter with actionable suggestions
- Exclude ambiguous characters option

### 🛡️ Breach Detection
- Integration with Have I Been Pwned API (10+ billion breached passwords)
- Automatic breach checking when adding passwords
- Bulk breach check for all passwords
- Privacy-first k-anonymity model
- Visual warnings and breach counts

### 📊 Security Dashboard
- Overall security score (0-100)
- Interactive charts (Chart.js)
  - Password strength distribution
  - Password age analysis
- Statistics cards (total, weak, breached, favorites)
- Actionable security recommendations

### 💾 Data Export
- Export passwords metadata to CSV
- Export notes metadata to CSV
- Excel/Google Sheets compatible
- Secure (no actual passwords exported)

### 📜 Password History
- Track last 5 password changes
- Timestamps and strength scores
- Visual timeline
- Encrypted storage

### 🌐 Browser Extension
- Chrome/Edge compatible
- Beautiful popup UI
- Connection status indicator
- Quick access to passwords

### 🎨 Enhanced UI
- Favorite passwords (star system)
- Password notes field
- Real-time strength feedback
- Modern, responsive design
- Glass morphism effects

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/secure-vault.git
cd secure-vault
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run database migrations**
```bash
python manage.py migrate
```

4. **Start the server**
```bash
python manage.py runserver 8080
```

5. **Access the application**
```
http://127.0.0.1:8080
```

## 📖 Documentation

- [Complete Guide](COMPLETE_GUIDE.md) - Comprehensive user guide
- [New Features](NEW_FEATURES.md) - Detailed feature documentation
- [Features Summary](FEATURES_SUMMARY.md) - Quick reference
- [Setup Guide](SETUP.md) - Installation instructions
- [Browser Extension](browser_extension/README.md) - Extension installation

## 🔒 Security

### Encryption
- All passwords encrypted with Fernet (AES-256)
- Master password hashed with PBKDF2
- Notes encrypted same as passwords
- Password history encrypted

### Privacy
- Breach checking uses k-anonymity
- No passwords in CSV exports
- Local-only by default
- No external data storage

### Best Practices
- Strong password enforcement
- Breach detection
- Password rotation reminders
- Security score tracking

## 🎯 Usage

### First Time Setup
1. Register a new account
2. Login with your credentials
3. Set up a master password
4. Start adding passwords!

### Adding a Password
1. Click "Add Password"
2. Use the password generator or enter your own
3. See real-time strength analysis
4. Get breach warnings if applicable
5. Save securely

### Security Dashboard
1. Click "Security" in navigation
2. View your security score
3. Check recommendations
4. Run breach checks
5. Export data for backup

### Browser Extension
1. Install from `browser_extension/` folder
2. Follow the [extension guide](browser_extension/README.md)
3. Quick access to passwords while browsing

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite
- **Encryption**: Cryptography (Fernet/AES-256)
- **Frontend**: Bootstrap 5.3.0, Chart.js
- **Icons**: Font Awesome 6.4.0
- **Animations**: AOS (Animate On Scroll)
- **API**: Have I Been Pwned API

## 📊 Project Statistics

- **Lines of Code**: ~1,500+ (Python, JavaScript, HTML/CSS)
- **Features**: 7 major features
- **Templates**: 13 HTML templates
- **API Endpoints**: 9 new endpoints
- **Documentation**: 5 comprehensive guides

## 🗂️ Project Structure

```
secure-vault/
├── vault/                      # Main Django app
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── urls.py                # URL routing
│   └── utils.py               # Utility functions
├── secure_vault/              # Django project settings
│   ├── settings.py            # Configuration
│   └── urls.py                # Main URL routing
├── templates/                 # HTML templates
│   ├── dashboard.html
│   ├── security_dashboard.html
│   ├── add_password.html
│   └── ...
├── browser_extension/         # Chrome/Edge extension
│   ├── manifest.json
│   ├── popup.html
│   └── ...
├── instance/                  # Database folder (gitignored)
├── requirements.txt           # Python dependencies
└── manage.py                  # Django management script
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Have I Been Pwned API](https://haveibeenpwned.com/API/v3) - Troy Hunt
- [Chart.js](https://www.chartjs.org/) - Chart.js contributors
- [Bootstrap](https://getbootstrap.com/) - Bootstrap team
- [Font Awesome](https://fontawesome.com/) - Font Awesome team
- [Django](https://www.djangoproject.com/) - Django Software Foundation

## 📧 Contact

Your Name - your.email@example.com

Project Link: [https://github.com/YOUR_USERNAME/secure-vault](https://github.com/YOUR_USERNAME/secure-vault)

## 🔮 Future Enhancements

- [ ] Two-Factor Authentication (2FA)
- [ ] Biometric login (WebAuthn)
- [ ] Password sharing between users
- [ ] Mobile app (React Native)
- [ ] Cloud sync (encrypted)
- [ ] Automatic password rotation
- [ ] Dark/Light theme toggle
- [ ] Import from other password managers

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

**Made with ❤️ and Django**
