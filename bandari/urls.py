# bandari/urls.py

from django.contrib import admin
from django.urls import path, include
from . import views
from .views import *

# Do not indent comments at the top level!

urlpatterns = [
    path('', views.login_view, name='login'),
    path('add_record/', views.add_record, name='add_record'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),

    # users urls
    path('users/', views.list_users, name='list_users'),
    path('users/add/', views.add_user, name='add'),
    path('users/edit/<int:user_id>/', views.edit_user, name='edit'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete'),

    # employment urls
    path("employment/add/", views.employmentAdd, name="employment_add"),
    path("employment/", views.employmentList, name="employment_list"),
    path("employment/edit/<int:pk>/", views.employmentUpdate, name="employment_edit"),
    path("employment/delete/<int:pk>/", views.employmentDelete, name="employment_delete"),
]
