from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import render

from ..models import Sale


@login_required
def dashboard(request):
    sales = Sale.objects.select_related('product', 'category', 'payment_mode')
    stats = sales.aggregate(
        sales_count=Count('id'),
        units_sold=Sum('quantity'),
    )

    context = {
        'customer_count': sales.values('email_id').distinct().count(),
        'sales_count': stats['sales_count'] or 0,
        'units_sold': stats['units_sold'] or 0,
        'revenue': sum(sale.total_amount for sale in sales),
        'recent_sales': sales[:8],
    }
    return render(request, 'seb01/dashboard.html', context)
