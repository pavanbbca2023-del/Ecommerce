from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, Order, Payment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ('name', 'slug', 'created_at')
	prepopulated_fields = {'slug': ('name',)}
	search_fields = ('name',)
	ordering = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('name', 'category', 'price', 'stock', 'is_active', 'created_at', 'image_tag')
	list_filter = ('category', 'is_active', 'created_at')
	search_fields = ('name', 'description')
	prepopulated_fields = {'slug': ('name',)}
	readonly_fields = ('created_at', 'updated_at', 'image_tag')
	fieldsets = (
		(None, {
			'fields': ('name', 'slug', 'category', 'description')
		}),
		('Pricing & Inventory', {
			'fields': ('price', 'stock', 'is_active')
		}),
		('Media', {
			'fields': ('image', 'image_tag')
		}),
		('Timestamps', {
			'fields': ('created_at', 'updated_at'),
			'classes': ('collapse',)
		}),
	)

	def image_tag(self, obj):
		if obj.image:
			return format_html('<img src="{}" style="max-height:80px;"/>', obj.image.url)
		return '-'

	image_tag.short_description = 'Image'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'user', 'total', 'status', 'created_at')
	readonly_fields = ('user', 'total', 'status', 'created_at')
	search_fields = ('user__username', 'id')
	list_filter = ('status', 'created_at')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
	list_display = ('id', 'order', 'amount', 'method', 'transaction_id', 'created_at')
	readonly_fields = ('order', 'amount', 'method', 'transaction_id', 'created_at')
	search_fields = ('transaction_id', 'order__id')
