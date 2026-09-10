# Course Management System (Django)

A simple Course Management System web application built with Django and SQLite.

## Features

- List all courses on the homepage
- Search courses by title, description, or instructor
- Filter courses by category
- Add a new course using Django `ModelForm`
- Edit existing courses
- Delete courses with a confirmation page
- View detailed course information
- **Course Statistics Dashboard** – at-a-glance metrics (totals, averages, per-category breakdown)
- **Seed management command** – populate the database with realistic sample data
- Bootstrap 5 responsive UI
- Django messages framework for feedback
- Django admin customization

## Project Structure

```text
course_management_system/
├── cms_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── courses/
│   ├── management/
│   │   └── commands/
│   │       └── seed_courses.py   ← NEW: seed sample data
│   ├── migrations/
│   │   └── __init__.py
│   ├── templates/
│   │   └── courses/
│   │       ├── base.html
│   │       ├── course_confirm_delete.html
│   │       ├── course_detail.html
│   │       ├── course_form.html
│   │       ├── course_list.html
│   │       └── dashboard.html    ← NEW: statistics dashboard
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── manage.py
└── README.md
```

## Setup Instructions

1. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

   On Windows:

   ```bash
   venv\Scripts\activate
   ```

2. **Install Django**

   ```bash
   pip install django
   ```

3. **Run migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin access)**

   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server**

   ```bash
   python manage.py runserver
   ```

6. **Open in browser**

   - App homepage: `http://127.0.0.1:8000/`
   - Dashboard: `http://127.0.0.1:8000/dashboard/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

7. **(Optional) Seed sample courses**

   ```bash
   python manage.py seed_courses
   ```

   To wipe existing data before seeding:

   ```bash
   python manage.py seed_courses --clear
   ```

## Model Summary

The `Course` model includes:

- `title`
- `description`
- `instructor`
- `duration_weeks`
- `price`
- `category`
- `is_active`
- `created_at`
- `updated_at`

## Notes

- SQLite is configured by default in `settings.py`.
- Templates use `{% url %}` tags and Django template inheritance.
- `CourseForm` includes custom validation using `clean_<field>()` and `clean()`.
- `Course` model uses `Meta.ordering = ['-created_at']`.
# Course-management-system
