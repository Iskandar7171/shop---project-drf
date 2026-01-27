from django.urls import path
from .views import CocaColaApiVIew


urlpatterns = [
    path('cola/', CocaColaApiVIew.as_view()),
    path('cola/<int:pk>/',CocaColaApiVIew.as_view())
]
