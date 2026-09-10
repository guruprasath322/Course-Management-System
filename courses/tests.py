"""
Unit tests for the courses app.

Run with:
    python manage.py test courses
"""

from decimal import Decimal

from django.test import Client, TestCase
from django.urls import reverse

from .models import Course


# ──────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────

def make_course(**kwargs):
    """Create and return a Course instance with sensible defaults."""
    defaults = {
        "title": "Test Course Title",
        "description": "A detailed description that is long enough to pass validation.",
        "instructor": "John Doe",
        "duration_weeks": 4,
        "price": Decimal("999.00"),
        "category": "programming",
        "is_active": True,
    }
    defaults.update(kwargs)
    return Course.objects.create(**defaults)


# ──────────────────────────────────────────────
# Model tests
# ──────────────────────────────────────────────

class CourseModelTest(TestCase):
    def test_str_returns_title(self):
        course = make_course(title="Django Basics")
        self.assertEqual(str(course), "Django Basics")

    def test_default_is_active(self):
        course = make_course()
        self.assertTrue(course.is_active)

    def test_created_at_auto_set(self):
        course = make_course()
        self.assertIsNotNone(course.created_at)

    def test_updated_at_auto_set(self):
        course = make_course()
        self.assertIsNotNone(course.updated_at)

    def test_ordering_newest_first(self):
        c1 = make_course(title="First Course")
        c2 = make_course(title="Second Course")
        courses = list(Course.objects.all())
        # newest (c2) should come first because Meta.ordering = ['-created_at']
        self.assertEqual(courses[0], c2)
        self.assertEqual(courses[1], c1)

    def test_get_category_display(self):
        course = make_course(category="data_science")
        self.assertEqual(course.get_category_display(), "Data Science")

    def test_price_decimal_precision(self):
        course = make_course(price=Decimal("1234.56"))
        self.assertEqual(course.price, Decimal("1234.56"))


# ──────────────────────────────────────────────
# Form tests
# ──────────────────────────────────────────────

class CourseFormTest(TestCase):
    def _valid_data(self, **overrides):
        data = {
            "title": "Valid Course Title",
            "description": "This description is definitely detailed enough for validation.",
            "instructor": "Jane Smith",
            "duration_weeks": 6,
            "price": "799.00",
            "category": "design",
            "is_active": True,
        }
        data.update(overrides)
        return data

    def _post_form(self, data):
        from .forms import CourseForm
        return CourseForm(data=data)

    def test_valid_form(self):
        form = self._post_form(self._valid_data())
        self.assertTrue(form.is_valid(), form.errors)

    def test_title_too_short(self):
        form = self._post_form(self._valid_data(title="Hi"))
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_instructor_too_short(self):
        form = self._post_form(self._valid_data(instructor="Al"))
        self.assertFalse(form.is_valid())
        self.assertIn("instructor", form.errors)

    def test_duration_zero_invalid(self):
        form = self._post_form(self._valid_data(duration_weeks=0))
        self.assertFalse(form.is_valid())
        self.assertIn("duration_weeks", form.errors)

    def test_duration_negative_invalid(self):
        form = self._post_form(self._valid_data(duration_weeks=-1))
        self.assertFalse(form.is_valid())
        self.assertIn("duration_weeks", form.errors)

    def test_duration_too_large_invalid(self):
        form = self._post_form(self._valid_data(duration_weeks=521))
        self.assertFalse(form.is_valid())
        self.assertIn("duration_weeks", form.errors)

    def test_negative_price_invalid(self):
        form = self._post_form(self._valid_data(price="-10.00"))
        self.assertFalse(form.is_valid())
        self.assertIn("price", form.errors)

    def test_zero_price_valid(self):
        form = self._post_form(self._valid_data(price="0.00"))
        self.assertTrue(form.is_valid(), form.errors)


# ──────────────────────────────────────────────
# View tests
# ──────────────────────────────────────────────

class CourseListViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse("course_list")
        self.c1 = make_course(title="Alpha Course", category="programming", price=Decimal("500.00"))
        self.c2 = make_course(title="Beta Course", category="design", price=Decimal("1500.00"))

    def test_list_page_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_list_uses_correct_template(self):
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, "courses/course_list.html")

    def test_search_by_title(self):
        response = self.client.get(self.url, {"q": "Alpha"})
        self.assertContains(response, "Alpha Course")
        self.assertNotContains(response, "Beta Course")

    def test_filter_by_category(self):
        response = self.client.get(self.url, {"category": "design"})
        self.assertContains(response, "Beta Course")
        self.assertNotContains(response, "Alpha Course")

    def test_sort_by_price_ascending(self):
        response = self.client.get(self.url, {"sort": "price"})
        self.assertEqual(response.status_code, 200)
        courses = list(response.context["courses"])
        self.assertEqual(courses[0], self.c1)  # 500 before 1500
        self.assertEqual(courses[1], self.c2)

    def test_sort_by_price_descending(self):
        response = self.client.get(self.url, {"sort": "-price"})
        courses = list(response.context["courses"])
        self.assertEqual(courses[0], self.c2)  # 1500 before 500

    def test_empty_search_shows_no_results_message(self):
        response = self.client.get(self.url, {"q": "nonexistent_xyz"})
        self.assertContains(response, "No courses found")


class CourseDetailViewTest(TestCase):
    def setUp(self):
        self.course = make_course()
        self.url = reverse("course_detail", kwargs={"pk": self.course.pk})

    def test_detail_page_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_detail_shows_course_title(self):
        response = self.client.get(self.url)
        self.assertContains(response, self.course.title)

    def test_detail_404_for_nonexistent(self):
        response = self.client.get(reverse("course_detail", kwargs={"pk": 9999}))
        self.assertEqual(response.status_code, 404)


class CourseCreateViewTest(TestCase):
    def setUp(self):
        self.url = reverse("course_add")

    def test_create_page_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_create_course_post(self):
        data = {
            "title": "Brand New Course",
            "description": "Enough detail in this description for the form to be valid.",
            "instructor": "Alice Wonder",
            "duration_weeks": 5,
            "price": "299.00",
            "category": "marketing",
            "is_active": True,
        }
        response = self.client.post(self.url, data)
        self.assertRedirects(response, reverse("course_list"))
        self.assertTrue(Course.objects.filter(title="Brand New Course").exists())

    def test_invalid_create_stays_on_form(self):
        response = self.client.post(self.url, {"title": "Hi"})  # too short
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "courses/course_form.html")


class CourseUpdateViewTest(TestCase):
    def setUp(self):
        self.course = make_course()
        self.url = reverse("course_edit", kwargs={"pk": self.course.pk})

    def test_update_page_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_update_course(self):
        data = {
            "title": "Updated Title Here",
            "description": "Updated description that is detailed enough to pass validation.",
            "instructor": "Bob Builder",
            "duration_weeks": 8,
            "price": "1200.00",
            "category": "business",
            "is_active": False,
        }
        response = self.client.post(self.url, data)
        self.assertRedirects(response, reverse("course_list"))
        self.course.refresh_from_db()
        self.assertEqual(self.course.title, "Updated Title Here")
        self.assertFalse(self.course.is_active)


class CourseDeleteViewTest(TestCase):
    def setUp(self):
        self.course = make_course()
        self.url = reverse("course_delete", kwargs={"pk": self.course.pk})

    def test_delete_confirmation_page_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_delete_course_on_post(self):
        response = self.client.post(self.url)
        self.assertRedirects(response, reverse("course_list"))
        self.assertFalse(Course.objects.filter(pk=self.course.pk).exists())


# ──────────────────────────────────────────────
# Dashboard view tests
# ──────────────────────────────────────────────

class CourseDashboardViewTest(TestCase):
    def setUp(self):
        self.url = reverse("course_dashboard")
        make_course(title="Active One", is_active=True, price=Decimal("500.00"))
        make_course(title="Active Two", is_active=True, price=Decimal("1500.00"))
        make_course(title="Inactive One", is_active=False, price=Decimal("300.00"))

    def test_dashboard_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_dashboard_correct_totals(self):
        response = self.client.get(self.url)
        self.assertEqual(response.context["total_courses"], 3)
        self.assertEqual(response.context["active_courses"], 2)
        self.assertEqual(response.context["inactive_courses"], 1)

    def test_dashboard_total_revenue(self):
        response = self.client.get(self.url)
        self.assertEqual(response.context["total_revenue"], Decimal("2300.00"))

    def test_dashboard_uses_correct_template(self):
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, "courses/dashboard.html")


# ──────────────────────────────────────────────
# CSV export view tests
# ──────────────────────────────────────────────

class CourseExportCsvViewTest(TestCase):
    def setUp(self):
        self.url = reverse("course_export_csv")
        self.c1 = make_course(title="Export Alpha", category="programming")
        self.c2 = make_course(title="Export Beta", category="design")

    def test_export_status_200(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_export_content_type(self):
        response = self.client.get(self.url)
        self.assertEqual(response["Content-Type"], "text/csv")

    def test_export_content_disposition(self):
        response = self.client.get(self.url)
        self.assertIn("courses.csv", response["Content-Disposition"])

    def test_export_contains_header_row(self):
        response = self.client.get(self.url)
        content = response.content.decode()
        self.assertIn("Title", content)
        self.assertIn("Instructor", content)
        self.assertIn("Price (INR)", content)

    def test_export_contains_course_data(self):
        response = self.client.get(self.url)
        content = response.content.decode()
        self.assertIn("Export Alpha", content)
        self.assertIn("Export Beta", content)

    def test_export_filtered_by_category(self):
        response = self.client.get(self.url, {"category": "programming"})
        content = response.content.decode()
        self.assertIn("Export Alpha", content)
        self.assertNotIn("Export Beta", content)

    def test_export_filtered_by_search(self):
        response = self.client.get(self.url, {"q": "Alpha"})
        content = response.content.decode()
        self.assertIn("Export Alpha", content)
        self.assertNotIn("Export Beta", content)

    def test_export_row_count_matches_courses(self):
        response = self.client.get(self.url)
        lines = [l for l in response.content.decode().splitlines() if l.strip()]
        # 1 header + 2 courses
        self.assertEqual(len(lines), 3)
