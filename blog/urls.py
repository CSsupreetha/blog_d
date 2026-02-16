from django.urls import path
from . import views


urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail),
    path('post/new/', views.post_new, name='post_new'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),
    path('api/posts/', views.post_list_api),
    path('api/posts/create/', views.post_create_api),
    path('api/posts/<int:pk>/update/', 
views.post_update_api),
path('api/posts/<int:pk>/delete/', 
views.post_delete_api),
]
