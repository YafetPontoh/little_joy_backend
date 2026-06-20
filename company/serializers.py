from rest_framework import serializers
from .models import CompanyActivity, ContactMessage

class CompanyActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyActivity
        fields = '__all__'  

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'