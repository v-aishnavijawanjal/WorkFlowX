
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("projects/", views.projects, name="projects"),
    path("projects/delete/<str:project_id>/", views.delete_project, name="delete_project"),
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("employees/", views.employees, name="employees"),

    path(
        "employees/edit/<str:employee_id>/",
        views.edit_employee,
        name="edit_employee"
    ),

    path(
        "employees/delete/<str:employee_id>/",
        views.delete_employee,
        name="delete_employee"
    ),
]
