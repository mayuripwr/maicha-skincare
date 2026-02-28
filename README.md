# 🌿 Maicha — Natural Skincare eCommerce

A full-stack Django eCommerce website for Maicha skincare brand.
**Stack:** Django 4.2 | MySQL | HTML/CSS/Vanilla JS

---

## 📁 Project Structure

```
maicha/
├── manage.py
├── requirements.txt
├── README.md
│
├── maicha_project/          ← Django project config
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── store/                   ← Main app
    ├── __init__.py
    ├── apps.py
    ├── models.py            ← Profile, OTP, Category, Product
    ├── views.py             ← All page views + auth logic
    ├── forms.py             ← Signup, Login, OTP, Profile forms
    ├── urls.py              ← URL routing
    ├── admin.py             ← Admin panel config
    ├── fixtures/
    │   └── initial_data.json  ← Sample categories & products
    ├── migrations/
    ├── templates/
    │   └── store/
    │       ├── base.html        ← Navbar + Footer + Messages
    │       ├── home.html        ← Home page
    │       ├── about.html       ← About Us page
    │       ├── products.html    ← Products listing
    │       ├── signup.html      ← Registration form
    │       ├── verify_otp.html  ← OTP verification
    │       ├── login.html       ← Login form
    │       └── profile.html     ← User profile
    └── static/
        └── store/
            ├── css/
            │   └── main.css     ← Complete brand CSS
            └── js/
                └── main.js      ← Navbar, animations, interactions
```

---

## 🚀 Setup Instructions

### 1. Prerequisites

- Python 3.10+
- MySQL 8.0+
- pip

### 2. Create & Activate Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note on mysqlclient (Windows):** If you encounter build errors, install via:
> ```bash
> pip install mysqlclient --only-binary=:all:
> ```
> Or install MySQL Connector Python as alternative:
> ```bash
> pip install mysql-connector-python
> # Then change ENGINE in settings.py to: 'mysql.connector.django'
> ```

### 4. Create MySQL Database

Open MySQL Workbench or terminal:

```sql
CREATE DATABASE maicha_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'maicha_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON maicha_db.* TO 'maicha_user'@'localhost';
FLUSH PRIVILEGES;
```

### 5. Configure settings.py

Open `maicha_project/settings.py` and update:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'maicha_db',
        'USER': 'maicha_user',       # your MySQL username
        'PASSWORD': 'your_password', # your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 6. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Load Sample Data (Categories + Products)

```bash
python manage.py loaddata store/fixtures/initial_data.json
```

### 8. Create Admin Superuser

```bash
python manage.py createsuperuser
```
Enter username, email, and password when prompted.

### 9. Collect Static Files (Production)

```bash
python manage.py collectstatic
```

### 10. Run Development Server

```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

---

## 📧 Email OTP Setup

### Development (Default — Console)
Emails print to terminal. In `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Production (Gmail SMTP)
1. Enable 2FA on your Gmail account
2. Generate an App Password: Google Account → Security → App Passwords
3. Update `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-16-char-app-password'
DEFAULT_FROM_EMAIL = 'Maicha <your-email@gmail.com>'
```

---

## 🛠 Admin Panel

Access at: **http://127.0.0.1:8000/admin/**

**What you can manage:**
- ✅ Add / edit / delete Products
- ✅ Manage Categories
- ✅ View registered users and profiles
- ✅ Monitor OTP records

**Adding a Product:**
1. Go to Admin → Products → Add Product
2. Fill in name, category, price, description
3. Upload product image
4. Check `Is Featured` or `Is Bestseller` to show on home page
5. Save

---

## 🎨 Customization

### Colors (CSS Variables in `main.css`)
```css
:root {
  --cream:        #F7F3EE;   /* Page background */
  --sage:         #7A9E7E;   /* Green accents */
  --bark:         #5C3D2E;   /* Primary dark */
  --terracotta:   #B5674B;   /* Highlight color */
  --beige:        #D9CDBC;   /* Subtle borders */
}
```

### Brand Name
Replace `Maicha` throughout templates if rebranding.

### Logo
Currently text-based. To add an image logo, replace in `base.html`:
```html
<div class="navbar-logo">
  <a href="{% url 'home' %}"><img src="{% static 'store/images/logo.png' %}" alt="Maicha" height="40"></a>
</div>
```

### Hero Image
The hero section uses an emoji placeholder. Add a real image:
```html
<!-- In home.html, replace the img-placeholder div with: -->
<img src="{% static 'store/images/hero.jpg' %}" alt="Maicha Skincare" />
```

---

## 🔒 Security Notes for Production

1. Set `DEBUG = False` in settings.py
2. Set `SECRET_KEY` from environment variable:
   ```python
   import os
   SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'fallback-key')
   ```
3. Set `ALLOWED_HOSTS = ['yourdomain.com']`
4. Configure HTTPS / SSL
5. Use environment variables for DB credentials

---

## 📦 Pages Summary

| URL | Page |
|-----|------|
| `/` | Home |
| `/about/` | About Us |
| `/products/` | Products (dynamic, from DB) |
| `/signup/` | Registration |
| `/verify-otp/` | OTP Verification |
| `/login/` | Login |
| `/logout/` | Logout |
| `/profile/` | User Profile (auth required) |
| `/admin/` | Django Admin |

---

## 🌿 Features Implemented

- ✅ User registration with email OTP verification
- ✅ Login / Logout with Django auth
- ✅ Profile page with update functionality
- ✅ Sticky responsive navbar (hamburger on mobile)
- ✅ Hero section with animations
- ✅ Scrolling marquee strip
- ✅ Collections grid
- ✅ Featured & Bestseller product sections
- ✅ Dynamic products page (from MySQL via Django ORM)
- ✅ Category filter (JS-powered)
- ✅ Product cards with hover effects
- ✅ About Us page with brand story
- ✅ CTA sections
- ✅ Responsive footer with newsletter
- ✅ Flash message toasts
- ✅ Scroll reveal animations
- ✅ Django Admin panel for content management
- ✅ Sample fixture data for quick start

---

*Built with 🌿 for Maicha — Pure Botanical Skincare*
