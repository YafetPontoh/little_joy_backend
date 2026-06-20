import json
from rest_framework import serializers
from .models import Article


class JSONOrStringField(serializers.JSONField):
    """
    JSONField yang juga menerima string JSON.
    Diperlukan karena frontend mengirim lewat multipart/form-data
    (ada upload gambar), sehingga field JSON tiba sebagai string.
    """
    def to_internal_value(self, data):
        if isinstance(data, str):
            try:
                data = json.loads(data)
            except ValueError:
                raise serializers.ValidationError('Format JSON tidak valid.')
        return super().to_internal_value(data)


class ArticleSerializer(serializers.ModelSerializer):
    content = JSONOrStringField(required=False)
    references = JSONOrStringField(required=False)

    class Meta:
        model = Article
        fields = '__all__'