from .authentication import login_view
from .dashboard import dashboard
from .inventory_sales import sale_create, sale_edit, sale_list

__all__ = [
    'login_view',
    'dashboard',
    'sale_list',
    'sale_create',
    'sale_edit',
]
