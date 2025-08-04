from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import User
import logging

logger = logging.getLogger(__name__)

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')
    requested_role = request.data.get('role')

    logger.debug(f"Attempting login with email: {email}, requested role: {requested_role}")

    if not email or not password:
        logger.warning("Email or password not provided")
        return Response(
            {'error': 'Please provide both email and password'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(email=email, password=password)
    if not user:
        logger.warning("Invalid credentials")
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Validate that the user's actual role matches the requested role
    if requested_role and user.role != requested_role:
        logger.warning(f"Role mismatch: user has role '{user.role}' but requested '{requested_role}'")
        return Response(
            {'error': f'Invalid role. Your account has role: {user.role}'},
            status=status.HTTP_403_FORBIDDEN
        )

    logger.info(f"Login successful for email: {email} with role: {user.role}")

    refresh = RefreshToken.for_user(user)
    return Response({
        'token': str(refresh.access_token),
        'user': {
            'email': user.email,
            'role': user.role
        }
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def validate_token(request):
    logger.debug(f"Validating token for user: {request.user.email}, Role: {request.user.role}")
    return Response({
        'user': {
            'email': request.user.email,
            'role': request.user.role
        }
    })

@api_view(['GET'])
def tweets_list(request):
    # Replace this with your actual tweet fetching logic or database query
    tweets = [
        {"id": 1, "username": "user1", "text": "Hello world!", "intent": ["safe"]},
        {"id": 2, "username": "user2", "text": "This is a flagged tweet.", "intent": ["threat"]},
        # ... more tweets ...
    ]
    return Response({"results": tweets})
