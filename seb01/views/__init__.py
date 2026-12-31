from .authentication import login_view
from .dashboard import dashboard
from .inventory_sales import (
    invoice_detail,
    sale_create,
    sale_edit,
    sale_list,
    vehicle_create,
    vehicle_delete,
    vehicle_list,
    vehicle_lookup,
)

__all__ = [
    'login_view',
    'dashboard',
    'sale_list',
    'sale_create',
    'sale_edit',
    'invoice_detail',
    'vehicle_create',
    'vehicle_list',
    'vehicle_delete',
    'vehicle_lookup',
]
