from django.urls import path
from .views import SchoolApiVIew,StudentApiVIew


urlpatterns = [
    path('school/', SchoolApiVIew.as_view()),
    path('school/<int:pk>/',SchoolApiVIew.as_view()),
    path('student/',StudentApiVIew.as_view()),
    path('student/<int:pk>/',StudentApiVIew.as_view()),
]
