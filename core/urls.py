from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("edit/<int:pk>/", views.project_edit, name="project_edit"),
    path("delete/<int:pk>/", views.project_delete, name="project_delete"),
]



