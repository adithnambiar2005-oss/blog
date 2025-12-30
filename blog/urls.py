from django.urls import path
from .views import index, post_detail, post_create, post_update, post_delete

urlpatterns = [
    path('', index, name='index'),
    path('post/<int:pk>/', post_detail, name='detail'),
    path('create/', post_create, name='create'),
    path('edit/<int:pk>/', post_update, name='edit'),
    path('delete/<int:pk>/', post_delete, name='delete'),
]
