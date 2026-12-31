from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import (
    dashboard,
    invoice_detail,
    login_view,
    sale_create,
    sale_edit,
    sale_list,
    vehicle_create,
    vehicle_delete,
    vehicle_list,
    vehicle_lookup,
)

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', dashboard, name='dashboard'),
    path('invoices/', sale_list, name='sale_list'),
    path('invoices/create/', sale_create, name='sale_create'),
    path('invoices/<int:pk>/', invoice_detail, name='invoice_detail'),
    path('invoices/<int:pk>/edit/', sale_edit, name='sale_edit'),
    path('vehicles/add/', vehicle_create, name='vehicle_create'),
    path('vehicles/', vehicle_list, name='vehicle_list'),
    path('vehicles/<int:pk>/delete/', vehicle_delete, name='vehicle_delete'),
    path('vehicles/lookup/', vehicle_lookup, name='vehicle_lookup'),
]
