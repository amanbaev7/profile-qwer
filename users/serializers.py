from rest_framework import serializers

from .models import User

class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',

            'full_name_ru',
            'full_name_ky',
            'full_name_en',

            'is_active',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'is_active',
            'created_at',
        ]


class UserCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',

            'full_name_ru',
            'full_name_ky',
            'full_name_en',

            'password',
            'password_confirm',
        ]

    # --- Validation ---

    def validate(self, attrs):

        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError(
                {"password": "Пароли не совпадают"}
            )

        return attrs

    # --- Create ---

    def create(self, validated_data):

        validated_data.pop('password_confirm')

        password = validated_data.pop('password')

        user = User(**validated_data)
        user.set_password(password)   # hashing
        user.save()

        return user
