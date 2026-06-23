from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('manage/', views.manage_faq, name='manage'),

    path('form/', views.faq_form, name='form'),

    path('edit/<int:id>/', views.edit_faq, name='edit'),

    path('delete/<int:id>/', views.delete_faq, name='delete'),
]