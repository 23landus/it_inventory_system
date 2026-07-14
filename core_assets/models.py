# core_assets/models.py
from django.db import models

class MainLocation(models.Model):
    """Branches like Nyabirongo Main Branch, Kampala Namanve, Maliba"""
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class SubLocation(models.Model):
    """Sub-locations like Hopper, Production Office, Server Room, etc."""
    main_location = models.ForeignKey(MainLocation, on_delete=models.CASCADE, related_name='sub_locations')
    name = models.CharField(max_length=100)

    class Meta:
        # Prevents duplicate sub-locations within the same main branch
        unique_together = ('main_location', 'name')

    def __str__(self):
        return f"{self.main_location.name} - {self.name}"

class StaffMember(models.Model):
    """Staff and Machine Operators who can be assigned assets"""
    ROLE_CHOICES = [
        ('OFFICE', 'Office Staff'),
        ('OPERATOR', 'Machine Operator'),
        ('FIELD', 'Field Staff'),
        ('IT', 'IT Personnel'),
    ]
    
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='OFFICE')
    
    # Track their baseline or primary working branch
    primary_location = models.ForeignKey(MainLocation, on_delete=models.SET_NULL, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.get_role_display()})"
    
    # Append to core_assets/models.py

class AssetCategory(models.Model):
    """Categories like Desktop, Laptop, Printer, C-Smart AI Machine, etc."""
    name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        verbose_name_plural = "Asset Categories"

    def __str__(self):
        return self.name

class SerializedAsset(models.Model):
    """High-value individual devices tracked by Serial Number / Asset Tag"""
    category = models.ForeignKey(AssetCategory, on_delete=models.PROTECT)
    brand = models.CharField(max_length=50, help_text="e.g., HP, Dell, Logitech")
    model_name = models.CharField(max_length=100, help_text="e.g., Latitude 5420, LaserJet M404")
    serial_number = models.CharField(max_length=100, unique=True)
    asset_tag = models.CharField(max_length=50, unique=True, blank=True, null=True, help_text="Internal tracking code")
    
    # Current Custody Status
    current_location = models.ForeignKey(SubLocation, on_delete=models.SET_NULL, null=True, blank=True)
    assigned_staff = models.ForeignKey(StaffMember, on_delete=models.SET_NULL, null=True, blank=True, help_text="Leave blank if assigned to a room/infrastructure only")
    
    status = models.CharField(max_length=20, choices=[
        ('IN_USE', 'In Use / Deployed'),
        ('STOCK', 'In Stock / Storage'),
        ('REPAIR', 'Under Maintenance / Repair'),
        ('SCRAPPED', 'Scrapped / Disposed'),
    ], default='STOCK')

    specifications = models.TextField(blank=True, null=True, help_text="RAM, Storage, Processor specs or specific AI machine parameters")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category.name} - {self.brand} {self.model_name} ({self.serial_number})"

class BulkInventory(models.Model):
    """Low-value items tracked in bulk quantities (Mice, HDMI Cables, Extensions, Toners)"""
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Logitech USB Mouse, HDMI Cable 3M")
    category = models.ForeignKey(AssetCategory, on_delete=models.PROTECT)
    location = models.ForeignKey(SubLocation, on_delete=models.CASCADE, help_text="Where this batch of stock is stored")
    
    quantity_in_stock = models.PositiveIntegerField(default=0)
    min_stock_threshold = models.PositiveIntegerField(default=5, help_text="Triggers email alert when stock drops below this number")

    class Meta:
        verbose_name_plural = "Bulk Inventories"
        unique_together = ('name', 'location')

    def __str__(self):
        return f"{self.name} at {self.location} (Qty: {self.quantity_in_stock})"
    

    # Append to core_assets/models.py

class MobileDevice(models.Model):
    """Module for tracking corporate phones and operator tablets"""
    STATUS_CHOICES = [
        ('ACTIVE', 'Active in Field'),
        ('BACKUP', 'In Backup Stock'),
        ('REPAIR', 'Under Repair'),
        ('LOST', 'Lost / Stolen'),
    ]

    device_name = models.CharField(max_length=100, help_text="e.g., Samsung Galaxy A15, Rugged Tablet X1")
    brand = models.CharField(max_length=50, help_text="e.g., Samsung, Tecno, Caterpillar")
    imei_number = models.CharField(max_length=50, unique=True, verbose_name="IMEI Number")
    sim_phone_number = models.CharField(max_length=20, blank=True, null=True, help_text="Assigned SIM Card Number (if applicable)")
    specifications = models.TextField(blank=True, null=True, help_text="Storage capacity, RAM, OS Version")
    
    # Tracking Custody & Location
    assigned_staff = models.ForeignKey('StaffMember', on_delete=models.SET_NULL, null=True, blank=True, help_text="Who currently has the device?")
    current_location = models.ForeignKey('SubLocation', on_delete=models.SET_NULL, null=True, blank=True, help_text="Where is this device physically based?")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='BACKUP')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} {self.device_name} (IMEI: {self.imei_number})"
    
    # Append to core_assets/models.py costings

class FinancialExpense(models.Model):
    """Module for auditing software subscriptions, internet packages, and repair costs"""
    EXPENSE_TYPES = [
        ('SOFTWARE', 'Software Subscription'),
        ('INTERNET', 'Internet Charges / Data Bundles'),
        ('REPAIR', 'IT Repair / Hardware Replacement'),
        ('MAINTENANCE', 'Routine Preventative Maintenance'),
    ]

    BILLING_CYCLES = [
        ('ONEOFF', 'One-Time Cost'),
        ('MONTHLY', 'Monthly Recurring'),
        ('YEARLY', 'Annual Recurring'),
    ]

    title = models.CharField(max_length=150, help_text="e.g., Office 365 Licensing, Main Branch Fiber Internet, Screen Repair")
    expense_type = models.CharField(max_length=20, choices=EXPENSE_TYPES)
    billing_cycle = models.CharField(max_length=15, choices=BILLING_CYCLES, default='ONEOFF')
    amount = models.DecimalField(max_digits=12, decimal_places=2, help_text="Cost in local currency")
    date_incurred = models.DateField(help_text="Date of payment or service execution")
    
    # Renewal Dates for active subscriptions/internet packages
    renewal_date = models.DateField(blank=True, null=True, help_text="Required for tracking recurring items")
    
    # Optional relationships to link costs directly back to assets or staff
    linked_asset = models.ForeignKey('SerializedAsset', on_delete=models.SET_NULL, null=True, blank=True, help_text="Link to specific device if this was a physical repair")
    linked_mobile = models.ForeignKey('MobileDevice', on_delete=models.SET_NULL, null=True, blank=True, help_text="Link to specific phone if this was a data bundle/repair")

    description = models.TextField(blank=True, null=True, help_text="Vendor specs, invoice references, invoice numbers")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_expense_type_display()} - {self.title} ({self.amount})"
    

    # Append to core_assets/models.py alerts

class AssetMovementLog(models.Model):
    """Automatically tracked history log for device handovers and relocations"""
    asset = models.ForeignKey('SerializedAsset', on_delete=models.CASCADE, related_name='movement_logs')
    moved_at = models.DateTimeField(auto_now_add=True)
    
    # Old Custody State
    previous_location = models.CharField(max_length=150, blank=True, null=True)
    previous_staff = models.CharField(max_length=150, blank=True, null=True)
    
    # New Custody State
    new_location = models.CharField(max_length=150, blank=True, null=True)
    new_staff = models.CharField(max_length=150, blank=True, null=True)
    
    action_type = models.CharField(max_length=50, default="RELOCATION")

    class Meta:
        ordering = ['-moved_at']

    def __str__(self):
        return f"{self.asset} moved on {self.moved_at.strftime('%Y-%m-%d %H:%M')}"