from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import redirect, render

from ..forms import SaleForm
from ..models import Sale


@login_required
def sale_list(request):
    query = request.GET.get('q', '').strip()
    sales = Sale.objects.select_related('product', 'category', 'color', 'payment_mode')
    if query:
        sales = sales.filter(
            Q(customer_name__icontains=query)
            | Q(mobile_number__icontains=query)
            | Q(chassis_number__icontains=query)
        )
    return render(request, 'seb01/sale_list.html', {'sales': sales, 'query': query})


@login_required
def sale_create(request):
    form = SaleForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Sale and inventory record added successfully.')
        return redirect('sale_list')
    return render(request, 'seb01/sale_form.html', {'form': form, 'title': 'Add Sale'})


@login_required
def sale_edit(request, pk):
    try:
        sale = Sale.objects.get(pk=pk)
    except Sale.DoesNotExist:
        raise Http404

    form = SaleForm(request.POST or None, instance=sale)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Record updated successfully.')
        return redirect('sale_list')
    return render(request, 'seb01/sale_form.html', {'form': form, 'title': 'Edit Sale'})
