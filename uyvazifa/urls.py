from django.urls import path
from .views import MaktabAPIView,OqituvchiAPIView,OquvchiAPIView,GuruxAPIView

urlpatterns = [
    path("maktab/", MaktabAPIView.as_view()),
    path("maktab/<int:pk>/", MaktabAPIView.as_view()),

    path("oquvchi/", OquvchiAPIView.as_view()),
    path("oquvchi/<int:pk>/", OquvchiAPIView.as_view()),

    path("oqituvchi/", OqituvchiAPIView.as_view()),
    path("oqituvchi/<int:pk>/", OqituvchiAPIView.as_view()),

    path("gurux/", GuruxAPIView.as_view()),
    path("gurux/<int:pk>/", GuruxAPIView.as_view()),
]