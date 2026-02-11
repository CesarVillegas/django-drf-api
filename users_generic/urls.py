from django.urls import path
from .views import UserListAPIView
from .views import UserAPIView

urlpatterns = [
    path("users/", UserAPIView.as_view()),            # lista
    path("users/<int:pk>/", UserAPIView.as_view()),   # detalle
]

