# 📄 Payroll Management System | سیستم مدیریت حقوق و دستمزد

[![Django](https://img.shields.io/badge/Django-6.1.3-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive, multi-tenant web application for generating employee payslips and exporting them to PDF. Built with Python, Django, and Bootstrap 5.

یک سیستم جامع و چند-کاربره (Multi-Tenant) تحت وب برای مدیریت پرسنل و صدور فیش‌های حقوقی با قابلیت خروجی PDF. این پروژه با استفاده از پایتون، جنگو و بوت‌استرپ ۵ طراحی شده است.

---

## ✨ Features | امکانات

### 🇬🇧 English Features
- **Multi-Tenant Architecture:** Each user has their own isolated dashboard. Data from different users is not visible to others.
- **Employee Management:** Add, edit, delete, and search for employees easily.
- **Smart Calculations:** Automatically calculates net payable (Base Salary + Benefits - Deductions).
- **Interactive Form:** Fetch employee details instantly via AJAX by entering their Personnel Code.
- **PDF Generation:** Export beautifully formatted A5 payslips using WeasyPrint.
- **Authentication:** Secure Login and Registration system.
- **Responsive Design:** Fully responsive UI using Bootstrap 5.

### 🇮🇷 امکانات (فارسی)
- **معماری چند-کاربره (Multi-Tenant):** هر کاربر محیط کاربری و اطلاعات کاملاً ایزوله و شخصی‌سازی شده خود را دارد.
- **مدیریت کارمندان:** امکان افزودن، ویرایش، حذف و جستجوی کارمندان به راحتی فراهم شده است.
- **محاسبات هوشمند:** محاسبه خودکار خالص پرداختی (حقوق پایه + مزایا - کسورات).
- **فرم تعاملی (AJAX):** دریافت آنی اطلاعات کارمند (نام، کد ملی، شماره بیمه) با وارد کردن کد پرسنلی و بدون رفرش صفحه.
- **خروجی PDF:** تولید و دانلود فیش حقوقی با طراحی زیبا و سایز A5 با استفاده از کتابخانه WeasyPrint.
- **احراز هویت:** سیستم ورود و ثبت‌نام امن برای مدیران.
- **طراحی واکنش‌گرا:** رابط کاربری کاملاً سازگار با موبایل و دسکتاپ با استفاده از Bootstrap 5.

---

## 🛠 Tech Stack | تکنولوژی‌های استفاده شده

- **Backend:** Python, Django (v6.1.3)
- **Frontend:** HTML, CSS, JavaScript, Bootstrap 5
- **Database:** SQLite3 (Default)
- **PDF Generator:** WeasyPrint
- **Icons & Fonts:** Vazirmatn Font, FontAwesome

---

## 🚀 Installation Guide | راهنمای نصب و راه‌اندازی

### 🇬🇧 English Setup
1. Clone the repository:
   git clone https://github.com/your-username/payroll-system.git
   cd payroll-system

2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate  (Windows)
   source venv/bin/activate  (Mac/Linux)

3. Install dependencies:
   pip install -r requirements.txt

4. Run database migrations:
   python manage.py migrate

5. Create a superuser (admin):
   python manage.py createsuperuser

6. Start the development server:
   python manage.py runserver

7. Open your browser and navigate to http://127.0.0.1:8000/

### 🇮🇷 راهنمای نصب (فارسی)
۱. ریپازیتوری را کلون کنید:
   git clone https://github.com/your-username/payroll-system.git
   cd payroll-system

۲. محیط مجازی (Virtual Environment) بسازید و فعال کنید:
   python -m venv venv
   venv\Scripts\activate  (ویندوز)
   source venv/bin/activate  (مک/لینوکس)

۳. پکیج‌های مورد نیاز را نصب کنید:
   pip install -r requirements.txt

۴. دیتابیس را بسازید:
   python manage.py migrate

۵. یک کاربر ادمین برای ورود به سایت بسازید:
   python manage.py createsuperuser

۶. سرور را اجرا کنید:
   python manage.py runserver

۷. مرورگر خود را باز کرده و به آدرس http://127.0.0.1:8000/ بروید.

---

## ⚠️ Important Note for Windows Users | نکته مهم برای کاربران ویندوز
If you are using Windows and encounter an error while generating PDF files, ensure that you have installed **GTK3 Runtime** and added it to your environment variables.
اگر در ویندوز هنگام خروجی PDF با خطا مواجه شدید، حتماً نرم‌افزار **GTK3 Runtime** را نصب کرده و مسیر آن را در متغیرهای محیطی سیستم تنظیم کنید.

---
Developed with ❤️ by [Rozhan Hedyati](https://github.com/your-username)
