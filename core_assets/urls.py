# core_assets/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('location/add/', views.add_location, name='add_location'),
    path('staff/add/', views.add_staff, name='add_staff'),

    # New Asset Paths
    path('asset/add-serialized/', views.add_serialized_asset, name='add_serialized_asset'),
    path('asset/add-bulk/', views.add_bulk_inventory, name='add_bulk_inventory'),
    path('category/add/', views.add_category, name='add_category'),
    path('device/mobile/add/', views.add_mobile_device, name='add_mobile_device'),
    path('finance/expense/add/', views.add_expense, name='add_expense'),
]