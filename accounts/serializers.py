from rest_framework import serializers

from .models import User


class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "phone", "password"]

        extra_kwargs = {
            "password": {
                "required": False,
                "write_only": True,
            },
            "email": {"required": False},
            "phone": {"required": False},
        }
        
        def validate(self, attrs):
         if not attrs.get('email') and not attrs.get('phone'):
            raise serializers.ValidationError(
                "Email or phone is required."
            )

         return attrs

        def create(self, validated_data):
         return User.objects.create_user(**validated_data)  