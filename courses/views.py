import csv

from django.contrib import messages
from django.db.models import Avg, Count, Q, Sum
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import CourseForm
from .models import Course

# Allowed sort fields exposed via ?sort= query param
_SORT_OPTIONS = {
    'title': 'title',
    '-title': '-title',
    'price': 'price',
    '-price': '-price',
    'duration': 'duration_weeks',
    '-duration': '-duration_weeks',
    'newest': '-created_at',
    'oldest': 'created_at',
}


class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q', '').strip()
        category = self.request.GET.get('category', '').strip()
        sort = self.request.GET.get('sort', 'newest')

        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query)
                | Q(description__icontains=search_query)
                | Q(instructor__icontains=search_query)
            )

        if category:
            queryset = queryset.filter(category=category)

        order_field = _SORT_OPTIONS.get(sort, '-created_at')
        queryset = queryset.order_by(order_field)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['selected_category'] = self.request.GET.get('category', '')
        context['selected_sort'] = self.request.GET.get('sort', 'newest')
        context['categories'] = Course.CATEGORY_CHOICES
        context['sort_options'] = [
            ('newest', 'Newest First'),
            ('oldest', 'Oldest First'),
            ('title', 'Title A → Z'),
            ('-title', 'Title Z → A'),
            ('price', 'Price Low → High'),
            ('-price', 'Price High → Low'),
            ('duration', 'Duration Short → Long'),
            ('-duration', 'Duration Long → Short'),
        ]
        return context


class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'


class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('course_list')

    def form_valid(self, form):
        messages.success(self.request, 'Course added successfully.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)


class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('course_list')

    def form_valid(self, form):
        messages.success(self.request, 'Course updated successfully.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)


class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'courses/course_confirm_delete.html'
    success_url = reverse_lazy('course_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Course deleted successfully.')
        return super().delete(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Course deleted successfully.')
        return super().form_valid(form)


class CourseDashboardView(TemplateView):
    """Aggregated statistics dashboard for all courses."""

    template_name = 'courses/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        total = Course.objects.count()
        active = Course.objects.filter(is_active=True).count()
        inactive = total - active

        # Per-category breakdown: count, total revenue, avg price
        category_stats = (
            Course.objects.values('category')
            .annotate(
                count=Count('id'),
                total_revenue=Sum('price'),
                avg_price=Avg('price'),
            )
            .order_by('-count')
        )

        # Attach human-readable labels
        category_label_map = dict(Course.CATEGORY_CHOICES)
        for row in category_stats:
            row['label'] = category_label_map.get(row['category'], row['category'].title())

        overall_agg = Course.objects.aggregate(
            total_revenue=Sum('price'),
            avg_price=Avg('price'),
            avg_duration=Avg('duration_weeks'),
        )

        context.update({
            'total_courses': total,
            'active_courses': active,
            'inactive_courses': inactive,
            'category_stats': list(category_stats),
            'total_revenue': overall_agg['total_revenue'] or 0,
            'avg_price': overall_agg['avg_price'] or 0,
            'avg_duration': overall_agg['avg_duration'] or 0,
            'recent_courses': Course.objects.filter(is_active=True)[:5],
        })
        return context


class CourseExportCsvView(View):
    """Stream all courses (or a filtered subset) as a CSV download.

    Supports the same ?q= and ?category= filters as CourseListView so users
    can export exactly what they see on screen.
    """

    def get(self, request, *args, **kwargs):
        search_query = request.GET.get('q', '').strip()
        category = request.GET.get('category', '').strip()

        queryset = Course.objects.all().order_by('title')

        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query)
                | Q(description__icontains=search_query)
                | Q(instructor__icontains=search_query)
            )

        if category:
            queryset = queryset.filter(category=category)

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="courses.csv"'

        writer = csv.writer(response)
        writer.writerow([
            'ID', 'Title', 'Instructor', 'Category', 'Duration (weeks)',
            'Price (INR)', 'Active', 'Created At', 'Updated At',
        ])

        for course in queryset:
            writer.writerow([
                course.pk,
                course.title,
                course.instructor,
                course.get_category_display(),
                course.duration_weeks,
                course.price,
                'Yes' if course.is_active else 'No',
                course.created_at.strftime('%Y-%m-%d %H:%M'),
                course.updated_at.strftime('%Y-%m-%d %H:%M'),
            ])

        return response
