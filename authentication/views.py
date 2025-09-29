from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny





from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
import json
# Alternative views.py for auth_app (if token issues persist)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny
import uuid

class LoginView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        return Response({
            'message': 'POST to this endpoint with username and password',
            'example': {
                'username': 'your_username',
                'password': 'your_password'
            }
        })
    
    def post(self, request):
        try:
            username = request.data.get('username')
            password = request.data.get('password')
            
            if not username or not password:
                return Response({
                    'error': 'Username and password required'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Authenticate user
            user = authenticate(username=username, password=password)
            
            if user and user.is_active:
                # Generate a simple token (for testing)
                simple_token = str(uuid.uuid4())
                
                return Response({
                    'token': simple_token,
                    'user_id': user.id,
                    'username': user.username,
                    'message': 'Login successful'
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'error': 'Invalid credentials'
                }, status=status.HTTP_401_UNAUTHORIZED)
                
        except Exception as e:
            return Response({
                'error': f'Server error: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class LogoutView(APIView):
    def post(self, request):
        try:
            if request.user and hasattr(request.user, 'auth_token'):
                request.user.auth_token.delete()
                return Response({
                    'message': 'Logged out successfully'
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'message': 'No active session found'
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'error': f'Error logging out: {str(e)}'
            }, status=status.HTTP_400_BAD_REQUEST)