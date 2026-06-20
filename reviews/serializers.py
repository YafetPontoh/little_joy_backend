from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    product_name = serializers.SerializerMethodField()

    class Meta:
        model = Review
        # Tambahkan 'location', 'ig_handle', dan 'image' ke dalam list:
        fields = ['id', 'product', 'product_name', 'user_name', 'location', 'ig_handle', 'image', 'rating', 'comment', 'source', 'is_approved', 'created_at']

    def get_product_name(self, obj):
        return str(obj.product) if obj.product_id else ''