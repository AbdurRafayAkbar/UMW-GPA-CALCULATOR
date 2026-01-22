from django.urls import path
from . import views
urlpatterns = [
    path("index/",views.calculate_gpa,name="gpa")
]
