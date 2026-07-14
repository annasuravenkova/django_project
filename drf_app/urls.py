from drf_app.api import PostListCreateAPIView, PostRetrieveUpdateDestroyAPIView, CategoryListCreateAPIView, \
    CategoryRetrieveUpdateDestroyAPIView
from django.urls import path

app_name = 'drf'

urlpatterns = [
    path('posts/', PostListCreateAPIView.as_view(), name='post-list-create'),
    path('posts/<int:pk>',PostRetrieveUpdateDestroyAPIView.as_view(), name='post-detail'),
    path('/api/v1/categories/', CategoryListCreateAPIView.as_view(), name='category-list-create'),
    path('api/v1/categories/<int:pk>',CategoryRetrieveUpdateDestroyAPIView.as_view(), name='category-detail'),
]
