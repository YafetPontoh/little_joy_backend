from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'product', 'rating', 'source', 'is_approved', 'created_at')
    list_filter = ('source', 'is_approved', 'rating')
    list_editable = ('is_approved',)
    search_fields = ('user_name', 'comment')