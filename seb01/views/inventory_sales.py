from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from ..forms import SaleForm, VehicleForm
from ..models import Parameters, Sale, Vehicle


@login_required
def vehicle_create(request):
    form = VehicleForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        vehicle = form.save()
        messages.success(request, f'Vehicle {vehicle.chassis_number} added successfully.')
        return redirect('vehicle_create')
    return render(request, 'seb01/vehicle_form.html', {
        'form': form,
        'title': 'Add Vehicle',
    })


@login_required
def vehicle_list(request):
    query = request.GET.get('q', '').strip()
    vehicles = Vehicle.objects.select_related('category', 'product', 'color')
    if query:
        vehicles = vehicles.filter(
            Q(chassis_number__icontains=query)
            | Q(vin_number__icontains=query)
            | Q(bin_number__icontains=query)
            | Q(product__name__icontains=query)
            | Q(color__name__icontains=query)
        )
    return render(request, 'seb01/vehicle_list.html', {
        'vehicles': vehicles,
        'query': query,
    })


@login_required
def vehicle_delete(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        chassis_number = vehicle.chassis_number
        vehicle.delete()
        messages.success(request, f'Vehicle {chassis_number} deleted successfully.')
        return redirect('vehicle_list')
    return redirect('vehicle_list')


@login_required
def sale_list(request):
    query = request.GET.get('q', '').strip()
    sales = Sale.objects.select_related('product', 'category', 'color', 'payment_mode')
    if query:
        sales = sales.filter(
            Q(invoice_number__icontains=query)
            | Q(customer_name__icontains=query)
            | Q(mobile_number__icontains=query)
            | Q(chassis_number__icontains=query)
        )
    return render(request, 'seb01/sale_list.html', {'sales': sales, 'query': query})


@login_required
def sale_create(request):
    form = SaleForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        sale = form.save()
        messages.success(request, 'Invoice created successfully.')
        return redirect('invoice_detail', pk=sale.pk)
    return render(request, 'seb01/sale_form.html', {'form': form, 'title': 'Create Invoice'})


@login_required
def sale_edit(request, pk):
    try:
        sale = Sale.objects.get(pk=pk)
    except Sale.DoesNotExist:
        raise Http404

    form = SaleForm(request.POST or None, instance=sale)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Invoice updated successfully.')
        return redirect('invoice_detail', pk=sale.pk)
    return render(request, 'seb01/sale_form.html', {'form': form, 'title': 'Edit Invoice'})


@login_required
def invoice_detail(request, pk):
    sale = get_object_or_404(
        Sale.objects.select_related('product', 'category', 'color', 'payment_mode'),
        pk=pk,
    )
    parameter_values = {
        'cgst_rate': Parameters.get_value('CGST_RATE', 0),
        'sgst_rate': Parameters.get_value('SGST_RATE', 0),
        'bank_name': Parameters.get_value('BANK_NAME', ''),
        'account_name': Parameters.get_value('ACCOUNT_NAME', ''),
        'account_number': Parameters.get_value('ACCOUNT_NUMBER', ''),
        'ifsc_code': Parameters.get_value('IFSC_CODE', ''),
        'branch_name': Parameters.get_value('BRANCH_NAME', ''),
    }
    return render(request, 'seb01/invoice_detail.html', {
        'sale': sale,
        'param': parameter_values,
    })
