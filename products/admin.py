from django.contrib import admin
from .models import Product, MonthlyPerformance

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'price', 'tag')
    search_fields = ('title', 'category')
    list_filter = ('category',)
    
admin.site.register(MonthlyPerformance)