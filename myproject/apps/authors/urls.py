from django.urls import path
from .views import AuthorListCreateAPIView, AuthorRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('', AuthorListCreateAPIView.as_view(), name="author-list-create"),
    path('<int:pk>/', AuthorRetrieveUpdateDestroyAPIView.as_view(), name="author-detail"),
]
