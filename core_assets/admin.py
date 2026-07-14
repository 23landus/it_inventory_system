# core_assets/admin.py
from django.contrib import admin
from .models import MainLocation, SubLocation, StaffMember

# This allows you to add sub-locations directly while viewing a Main Location!
class SubLocationInline(admin.TabularInline):
    model = SubLocation
    extra = 1  # Number of empty slots to display by default

@admin.register(MainLocation)
class MainLocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    inlines = [SubLocationInline]

@admin.register(SubLocation)
class SubLocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'main_location')
    list_filter = ('main_location',)
    search_fields = ('name', 'main_location__name')

@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'role', 'primary_location', 'is_active')
    list_filter = ('role', 'primary_location', 'is_active')
    search_fields = ('first_name', 'last_name', 'email')