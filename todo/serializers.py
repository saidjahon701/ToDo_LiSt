from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "full_name", "role", "is_active", "is_staff", "date_joined"]
        read_only_fields = ["is_staff", "date_joined"]
