from rest_framework import serializers
from .models import Service


class ServiceSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Service
        fields = [
            "id",
            "title",
            "description",
            "price",
            "image",
            "category",
            "category_name",
            "created_at",
        ]