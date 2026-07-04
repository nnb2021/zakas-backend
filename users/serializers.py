from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "full_name", "phone", "password"]

    def create(self, validated_data):
        user = User(
            username=validated_data["username"],
            full_name=validated_data.get("full_name", ""),
            phone=validated_data["phone"],
        )
        user.set_password(validated_data["password"])
        user.save()
        return user