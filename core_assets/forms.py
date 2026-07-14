# core_assets/forms.py
from django import forms
from .models import MainLocation, SubLocation, StaffMember

class MainLocationForm(forms.ModelForm):
    class Meta:
        model = MainLocation
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Maliba Branch'}),
        }

class SubLocationForm(forms.ModelForm):
    class Meta:
        model = SubLocation
        fields = ['main_location', 'name']
        widgets = {
            'main_location': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Quality Lab'}),
        }

class StaffMemberForm(forms.ModelForm):
    class Meta:
        model = StaffMember
        fields = ['first_name', 'last_name', 'email', 'role', 'primary_location']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-select'}),
            'primary_location': forms.Select(attrs={'class': 'form-select'}),
        }



        # Append to core_assets/forms.py
from .models import AssetCategory, SerializedAsset, BulkInventory

class AssetCategoryForm(forms.ModelForm):
    class Meta:
        model = AssetCategory
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., C-Smart AI Machine'}),
        }

class SerializedAssetForm(forms.ModelForm):
    class Meta:
        model = SerializedAsset
        fields = ['category', 'brand', 'model_name', 'serial_number', 'asset_tag', 'current_location', 'assigned_staff', 'status', 'specifications']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'brand': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., HP'}),
            'model_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., ProDesk 600'}),
            'serial_number': forms.TextInput(attrs={'class': 'form-control'}),
            'asset_tag': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Optional internal tag'}),
            'current_location': forms.Select(attrs={'class': 'form-select'}),
            'assigned_staff': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'specifications': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'RAM, Storage, OS details, etc.'}),
        }

class BulkInventoryForm(forms.ModelForm):
    class Meta:
        model = BulkInventory
        fields = ['name', 'category', 'location', 'quantity_in_stock', 'min_stock_threshold']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Logitech USB Mouse'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.Select(attrs={'class': 'form-select'}),
            'quantity_in_stock': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'min_stock_threshold': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }


        # Append to core_assets/forms.py mobile device form
from .models import MobileDevice

class MobileDeviceForm(forms.ModelForm):
    class Meta:
        model = MobileDevice
        fields = ['device_name', 'brand', 'imei_number', 'sim_phone_number', 'specifications', 'assigned_staff', 'current_location', 'status']
        widgets = {
            'device_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Galaxy A15'}),
            'brand': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Samsung'}),
            'imei_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter 15-digit IMEI'}),
            'sim_phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., +2567... (Optional)'}),
            'specifications': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': '64GB Storage, 4GB RAM, Android 13'}),
            'assigned_staff': forms.Select(attrs={'class': 'form-select'}),
            'current_location': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


        # Append to core_assets/forms.py cost management form
from .models import FinancialExpense

class FinancialExpenseForm(forms.ModelForm):
    class Meta:
        model = FinancialExpense
        fields = ['title', 'expense_type', 'billing_cycle', 'amount', 'date_incurred', 'renewal_date', 'linked_asset', 'linked_mobile', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Antivirus Premium Renewal'}),
            'expense_type': forms.Select(attrs={'class': 'form-select'}),
            'billing_cycle': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'date_incurred': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'renewal_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'linked_asset': forms.Select(attrs={'class': 'form-select'}),
            'linked_mobile': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Invoice #INV-2026-001 from supplier...'}),
        }