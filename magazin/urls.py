from django.urls import path
from .views import MarketAPIView,PhoneAPIView

urlpatterns = [
    path("market/", MarketAPIView.as_view()),
    path("market/<int:pk>/", MarketAPIView.as_view()),
    path("phone/", PhoneAPIView.as_view()),
    path("phone/<int:pk>/", PhoneAPIView.as_view()),

]