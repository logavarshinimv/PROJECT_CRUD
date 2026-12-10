from django.urls import path

from . import views

app_name = "students"

urlpatterns = [
    path("", views.home, name="home"),
    path("add/", views.add_student, name="add"),
    path("update/<int:pk>/", views.update_student, name="update"),
    path("delete/<int:pk>/", views.delete_student, name="delete"),
]
