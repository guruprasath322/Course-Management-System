"""
Management command to seed the database with sample course data.

Usage:
    python manage.py seed_courses
    python manage.py seed_courses --clear   # clears existing data first
"""

from decimal import Decimal

from django.core.management.base import BaseCommand

from courses.models import Course

SAMPLE_COURSES = [
    {
        "title": "Python for Beginners",
        "description": (
            "A comprehensive introduction to Python programming. "
            "Learn variables, data types, loops, functions, and object-oriented programming "
            "with hands-on exercises and real-world projects."
        ),
        "instructor": "Alice Johnson",
        "duration_weeks": 6,
        "price": Decimal("999.00"),
        "category": "programming",
        "is_active": True,
    },
    {
        "title": "Data Science with Pandas & NumPy",
        "description": (
            "Master data manipulation and analysis using Pandas and NumPy. "
            "Topics include DataFrames, data cleaning, aggregation, and exploratory data analysis "
            "on real datasets."
        ),
        "instructor": "Bob Smith",
        "duration_weeks": 8,
        "price": Decimal("1499.00"),
        "category": "data_science",
        "is_active": True,
    },
    {
        "title": "UI/UX Design Fundamentals",
        "description": (
            "Learn the principles of user interface and user experience design. "
            "Covers wireframing, prototyping, colour theory, typography, and usability testing "
            "using Figma and Adobe XD."
        ),
        "instructor": "Carol White",
        "duration_weeks": 5,
        "price": Decimal("1199.00"),
        "category": "design",
        "is_active": True,
    },
    {
        "title": "Digital Marketing Strategy",
        "description": (
            "Build end-to-end digital marketing campaigns. "
            "Covers SEO, SEM, content marketing, social media strategy, email marketing, "
            "and analytics dashboards."
        ),
        "instructor": "David Lee",
        "duration_weeks": 4,
        "price": Decimal("799.00"),
        "category": "marketing",
        "is_active": True,
    },
    {
        "title": "Business Finance for Non-Finance Managers",
        "description": (
            "Demystify financial statements and business metrics. "
            "Learn profit & loss, balance sheets, cash flow, budgeting, and KPIs "
            "so you can make better business decisions without a finance background."
        ),
        "instructor": "Emily Davis",
        "duration_weeks": 3,
        "price": Decimal("699.00"),
        "category": "business",
        "is_active": True,
    },
    {
        "title": "Machine Learning with scikit-learn",
        "description": (
            "Hands-on machine learning from linear regression to ensemble methods. "
            "Build, evaluate, and tune classification and regression models using "
            "scikit-learn, with real-world case studies."
        ),
        "instructor": "Frank Chen",
        "duration_weeks": 10,
        "price": Decimal("1999.00"),
        "category": "data_science",
        "is_active": True,
    },
    {
        "title": "Advanced Django REST Framework",
        "description": (
            "Build production-grade REST APIs with Django and DRF. "
            "Covers serializers, ViewSets, authentication (JWT/OAuth2), rate limiting, "
            "versioning, and OpenAPI documentation."
        ),
        "instructor": "Grace Kim",
        "duration_weeks": 7,
        "price": Decimal("1299.00"),
        "category": "programming",
        "is_active": True,
    },
    {
        "title": "Photography & Lightroom Editing",
        "description": (
            "Go from smartphone snapshots to stunning photographs. "
            "Learn composition, lighting, exposure, and professional post-processing "
            "with Adobe Lightroom."
        ),
        "instructor": "Henry Brown",
        "duration_weeks": 4,
        "price": Decimal("599.00"),
        "category": "other",
        "is_active": False,
    },
]


class Command(BaseCommand):
    help = "Seed the database with sample course data."

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Delete all existing courses before seeding.",
        )

    def handle(self, *args, **options):
        if options["clear"]:
            deleted_count, _ = Course.objects.all().delete()
            self.stdout.write(
                self.style.WARNING(f"Deleted {deleted_count} existing course(s).")
            )

        created = 0
        skipped = 0
        for data in SAMPLE_COURSES:
            _, was_created = Course.objects.get_or_create(
                title=data["title"],
                defaults=data,
            )
            if was_created:
                created += 1
            else:
                skipped += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeding complete: {created} course(s) created, {skipped} already existed."
            )
        )
