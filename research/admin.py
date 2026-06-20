from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'content_type', 'created_at')
    list_filter = ('content_type',)
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'summary')