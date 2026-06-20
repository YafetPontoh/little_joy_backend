from django.contrib import admin
from .models import CompanyActivity, SurveySummary, SurveyResponse, HeroSlide, SurveyHighlight, ContactMessage

admin.site.register(CompanyActivity)
admin.site.register(SurveySummary)
admin.site.register(SurveyResponse)

@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'badge_text', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    
@admin.register(SurveyHighlight)
class SurveyHighlightAdmin(admin.ModelAdmin):
    list_display = ('value', 'label', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    readonly_fields = ('name', 'email', 'message', 'created_at') # Supaya tidak bisa diedit, hanya dibaca
    ordering = ('-created_at',)