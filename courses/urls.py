from django.urls import path

from .views import (
    CourseDashboardView,
    CourseCreateView,
    CourseDeleteView,
    CourseDetailView,
    CourseExportCsvView,
    CourseListView,
    CourseUpdateView,
)

urlpatterns = [
    path('', CourseListView.as_view(), name='course_list'),
    path('dashboard/', CourseDashboardView.as_view(), name='course_dashboard'),
    path('courses/add/', CourseCreateView.as_view(), name='course_add'),
    path('courses/export/csv/', CourseExportCsvView.as_view(), name='course_export_csv'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course_detail'),
    path('courses/<int:pk>/edit/', CourseUpdateView.as_view(), name='course_edit'),
    path('courses/<int:pk>/delete/', CourseDeleteView.as_view(), name='course_delete'),
]
