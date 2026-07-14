# core_assets/signals.py
from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import SerializedAsset, AssetMovementLog

@receiver(pre_save, sender=SerializedAsset)
def track_asset_changes(sender, instance, **kwargs):
    """Intercepts the asset right before saving to log location or staff changes"""
    # If the asset is brand new, don't log a transfer yet
    if not instance.pk:
        return

    try:
        old_instance = SerializedAsset.objects.get(pk=instance.pk)
    except SerializedAsset.DoesNotExist:
        return

    # Check if location or user changed
    location_changed = old_instance.current_location != instance.current_location
    staff_changed = old_instance.assigned_staff != instance.assigned_staff

    if location_changed or staff_changed:
        AssetMovementLog.objects.create(
            asset=instance,
            previous_location=str(old_instance.current_location) if old_instance.current_location else "None / Storage",
            previous_staff=str(old_instance.assigned_staff) if old_instance.assigned_staff else "Unassigned",
            new_location=str(instance.current_location) if instance.current_location else "None / Storage",
            new_staff=str(instance.assigned_staff) if instance.assigned_staff else "Unassigned",
            action_type="LOCATION CHANGED" if location_changed and not staff_changed else "STAFF HANDOVER" if staff_changed and not location_changed else "TRANSFER & HANDOVER"
        )