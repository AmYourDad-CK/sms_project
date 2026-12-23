# students/urls.py
from django.urls import path
from . import views, views_fbv

app_name = "students"
urlpatterns = [
    path("", views.StudentListView.as_view(), name="list"),
    path("fbv/", views_fbv.student_list, name="list_fbv"),
    path("create/", views.StudentCreateView.as_view(), name="create"),
    path("<int:pk>/", views.StudentDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", views.StudentUpdateView.as_view(), name="update"),
    path("<int:pk>/delete/", views.StudentDeleteView.as_view(), name="delete"),
]