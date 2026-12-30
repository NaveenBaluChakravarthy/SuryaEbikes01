from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import dashboard, login_view, sale_create, sale_edit, sale_list

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', dashboard, name='dashboard'),
    path('sales/', sale_list, name='sale_list'),
    path('sales/add/', sale_create, name='sale_create'),
    path('sales/<int:pk>/edit/', sale_edit, name='sale_edit'),
]
