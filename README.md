# 🛍️ E-commerce API

A Django + Django REST Framework backend project for an e-commerce platform.  
Currently focused on setting up the base structure, models, and a custom admin dashboard.

---

## 🔧 Stack
- Python 3.12  
- Django 5+  
- Django REST Framework  
- TailwindCSS + Chart.js (for admin UI)

---

## 📁 Current Progress 
- Project initialized with Django & DRF  
- `Product` and `Order` models created  
- Custom admin dashboard template set up  
- Admin panel running at `/admin/`

---

---

## 🗓️ Progress Log

- **Oct 24, 2025** – Project initialized, virtual environment set up, Product & Order models created, custom admin dashboard added.


## ⚙️ Setup
```bash
git clone https://github.com/ugochukwuemeka-cloud/Cloud-Documentation.git
cd ecommerce-api
python -m venv venv
source venv/Scripts/activate
pip install django djangorestframework
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
