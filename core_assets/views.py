# core_assets/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import models
from django.db.models import Sum

# Core Database Models
from .models import (
    MainLocation, 
    SubLocation, 
    StaffMember, 
    SerializedAsset, 
    BulkInventory, 
    MobileDevice, 
    FinancialExpense
)

# Core Web Forms
from .forms import (
    MainLocationForm, 
    SubLocationForm, 
    StaffMemberForm, 
    AssetCategoryForm, 
    SerializedAssetForm, 
    BulkInventoryForm, 
    MobileDeviceForm, 
    FinancialExpenseForm
)

def dashboard(current_request):
    """The central control console showing total metrics, costs, and high-level inventory data"""
    
    # 1. Query the actual Financial ledger to calculate aggregate expenditures
    cost_aggregation = FinancialExpense.objects.aggregate(total_sum=Sum('amount'))
    total_cost_spent = cost_aggregation['total_sum'] or 0.00

    # 2. Query low stock items explicitly by evaluating remaining vs minimum alert setpoints
    low_stock = BulkInventory.objects.filter(
        quantity_in_stock__lt=models.F('min_stock_threshold')
    )

    context = {
        'total_assets': SerializedAsset.objects.count(),
        'total_staff': StaffMember.objects.count(),
        'total_branches': MainLocation.objects.count(),
        'total_cost': total_cost_spent,
        'low_stock_items': low_stock,
    }
    return render(current_request, 'core_assets/dashboard.html', context)

def add_location(current_request):
    """Handles adding Main locations and sub-locations on a single page"""
    main_form = MainLocationForm(current_request.POST or None)
    sub_form = SubLocationForm(current_request.POST or None)
    
    if current_request.method == 'POST':
        if 'submit_main' in current_request.POST and main_form.is_valid():
            main_form.save()
            messages.success(current_request, "Main branch added successfully!")
            return redirect('add_location')
        
        if 'submit_sub' in current_request.POST and sub_form.is_valid():
            sub_form.save()
            messages.success(current_request, "Sub-location added successfully!")
            return redirect('add_location')
            
    context = {
        'main_form': main_form,
        'sub_form': sub_form,
        'all_main_locations': MainLocation.objects.all(),
    }
    return render(current_request, 'core_assets/add_location.html', context)

def add_staff(current_request):
    """Handles registering new operators or field staff members"""
    form = StaffMemberForm(current_request.POST or None)
    if current_request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(current_request, "Staff member successfully registered!")
        return redirect('dashboard')
        
    return render(current_request, 'core_assets/add_staff.html', {'form': form})

def add_category(request):
    """Admin view to dynamically register a generic equipment category"""
    form = AssetCategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f"Category '{form.cleaned_data['name']}' added successfully!")
        return redirect('dashboard')
    return render(request, 'core_assets/add_category.html', {'form': form})

def add_serialized_asset(request):
    """Admin view to input discrete machines with distinct serial identifiers"""
    form = SerializedAssetForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        asset = form.save()
        messages.success(request, f"Successfully tracked {asset.brand} {asset.model_name}!")
        return redirect('dashboard')
    return render(request, 'core_assets/add_serialized.html', {'form': form})

def add_bulk_inventory(request):
    """Admin view to record batch-tracked consumables or cords"""
    form = BulkInventoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        bulk_item = form.save()
        messages.success(request, f"Stock updated for {bulk_item.name}!")
        return redirect('dashboard')
    return render(request, 'core_assets/add_bulk.html', {'form': form})

def add_mobile_device(request):
    """View to register field phones and operator tablets"""
    form = MobileDeviceForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        device = form.save()
        messages.success(request, f"Mobile Device {device.brand} {device.device_name} registered successfully!")
        return redirect('dashboard')
    return render(request, 'core_assets/add_mobile.html', {'form': form})

def add_expense(request):
    """View to log a new cost or subscription entry"""
    form = FinancialExpenseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        expense = form.save()
        messages.success(request, f"Financial expense '{expense.title}' recorded successfully!")
        return redirect('dashboard')
    return render(request, 'core_assets/add_expense.html', {'form': form})