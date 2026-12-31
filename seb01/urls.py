from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import dashboard, invoice_detail, login_view, sale_create, sale_edit, sale_list

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', dashboard, name='dashboard'),
    path('invoices/', sale_list, name='sale_list'),
    path('invoices/create/', sale_create, name='sale_create'),
    path('invoices/<int:pk>/', invoice_detail, name='invoice_detail'),
    path('invoices/<int:pk>/edit/', sale_edit, name='sale_edit'),
]
