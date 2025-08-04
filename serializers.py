from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = ['id', 'email', 'name', 'role', 'is_active', 'is_staff', 'date_joined', 'last_login', 'password']
        read_only_fields = ['id', 'date_joined', 'last_login']
    
    def create(self, validated_data):
        # Create user with a default password
        user = User.objects.create_user(
            email=validated_data['email'],
            name=validated_data.get('name', ''),
            role=validated_data.get('role', 'investigator'),
            is_active=validated_data.get('is_active', True),
            is_staff=validated_data.get('is_staff', False),
            password=validated_data.get('password')
        )
        return user
    
    def update(self, instance, validated_data):
        # Update user fields
        instance.email = validated_data.get('email', instance.email)
        instance.name = validated_data.get('name', instance.name)
        instance.role = validated_data.get('role', instance.role)
        instance.is_active = validated_data.get('is_active', instance.is_active)
        instance.is_staff = validated_data.get('is_staff', instance.is_staff)

        password = validated_data.get('password', None)
        if password:
            instance.set_password(password)
        
        instance.save()
        return instance 