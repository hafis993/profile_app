from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
path('profiles/', views.profile_list, name='profile_list'),

    # Profile
    path('add-profile/', views.add_profile, name='add_profile'),
    path('edit-profile/<int:pk>/', views.edit_profile, name='edit_profile'),
    path('delete-profile/<int:pk>/', views.delete_profile, name='delete_profile'),

    # Experience
    path('add-experience/', views.add_experience, name='add_experience'),
    path('edit-experience/<int:pk>/', views.edit_experience, name='edit_experience'),
    path('delete-experience/<int:pk>/', views.delete_experience, name='delete_experience'),

    # Project
    path('add-project/', views.add_project, name='add_project'),
    path('edit-project/<int:pk>/', views.edit_project, name='edit_project'),
    path('delete-project/<int:pk>/', views.delete_project, name='delete_project'),
]
