from django.urls import path
from . import views
urlpatterns = [
    path("gpa/",views.calculate_gpa,name="gpa")
]
