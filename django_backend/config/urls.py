
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("search/", views.dashboard_search, name="dashboard_search"),
    path("reports/", views.reports, name="reports"),
    path("settings/", views.settings_view, name="settings"),
    path("notifications/", views.notifications, name="notifications"),
    path("leave-requests/", views.leave_requests, name="leave_requests"),
    path("attendance/", views.attendance, name="attendance"),
    path("tasks/", views.tasks, name="tasks"),
    path("tasks/delete/<str:task_id>/", views.delete_task, name="delete_task"),
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path("employees/", views.employees, name="employees"),

    path("projects/", views.projects, name="projects"),

    path(
        "projects/edit/<str:project_id>/",
        views.edit_project,
        name="edit_project"
    ),

    path(
        "projects/delete/<str:project_id>/",
        views.delete_project,
        name="delete_project"
    ),
]
