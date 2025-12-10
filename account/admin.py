from django.contrib import admin
from .models import UserProfile, Address


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
	list_display = ('user', 'phone', 'city', 'country', 'created_at')
	search_fields = ('user__username', 'user__email', 'phone')
	readonly_fields = ('created_at', 'updated_at')
	fieldsets = (
		(None, {'fields': ('user', 'profile_picture')}),
		('Contact', {'fields': ('phone', 'address', 'city', 'state', 'postal_code', 'country')}),
		('Personal', {'fields': ('gender', 'date_of_birth')}),
		('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
	)


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
	list_display = ('full_name', 'user', 'address_type', 'city', 'country', 'is_default')
	list_filter = ('address_type', 'country', 'is_default')
	search_fields = ('user__username', 'full_name', 'phone')
	readonly_fields = ('created_at', 'updated_at')
	fieldsets = (
		(None, {'fields': ('user', 'address_type', 'is_default')}),
		('Recipient', {'fields': ('full_name', 'phone')}),
		('Address', {'fields': ('address_line_1', 'address_line_2', 'city', 'state', 'postal_code', 'country')}),
		('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
	)
