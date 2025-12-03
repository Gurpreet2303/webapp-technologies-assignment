# **Case Study Web Application – Django Project**

This project is a Django-based web application developed for the *Web Application Technologies* module. The aim of the system is to create a modern, responsive website that displays organisation information, services, news updates, and supports user interaction through a contact form. The project demonstrates the full development workflow from static page design to dynamic data management with extended features.

---

## **✨ Features**
- Responsive interface using **Bulma CSS**
- Template inheritance with a consistent header, footer, and navigation
- Dynamic pages loading data from Django models
- Models included: **OrganisationInfo, Service, NewsItem, ContactMessage**
- SEO-friendly URLs using **slugs** for services and news posts
- **Search functionality** on the Services page
- **Contact form** with validation, database storage, and email notification (console backend)
- Customised Django Admin with search, filters, and ordering
- Automated database population using **`python manage.py seed_demo`**

---

## **📦 Installation & Setup**

Run the following steps to set up the project locally:

```bash
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scriptsctivate     # Windows
# OR
source .venv/bin/activate   # Mac/Linux

# 2. Install required dependencies
pip install django

# 3. Apply database migrations
python manage.py makemigrations
python manage.py migrate

# 4. (Optional) Seed demo data
python manage.py seed_demo

# 5. Start the development server
python manage.py runserver
```

Open the site in your browser:

```
http://127.0.0.1:8000/
```

---

## **🔐 Admin Access**

Create a superuser:

```bash
python manage.py createsuperuser
```

Access the Django admin panel:

```
http://127.0.0.1:8000/admin/
```

---

## **📁 Project Structure**
```
main/               # Core application (models, views, admin, urls)
templates/          # HTML templates with base layout and page-specific views
static/             # CSS and other static assets
management/commands # Custom seed_demo script to populate demo data
```

---

## **📌 Required Assessment Checkpoints**
The project includes all required commits:

- CHECKPOINT - design stage completed
- CHECKPOINT - content populated from database
- CHECKPOINT - model extended

Additional commits include extra features and enhancements such as slugs, search, contact form, and admin customisations.

---

## **📜 License**
This project is created solely for academic use as part of Leeds Beckett University coursework.
