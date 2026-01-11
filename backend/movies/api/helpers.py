from rest_framework import status
from rest_framework.response import Response
from typing import Optional


def validate_serializer(serializer_class, data):
    serializer = serializer_class(data=data)
    serializer.is_valid(raise_exception=True)
    return serializer


def response_error(message: str, status_code: int = status.HTTP_400_BAD_REQUEST, data: Optional[dict] = None) -> Response:
    return Response({
        'status': 'error',
        'message': message,
        'data': data or {}
    }, status=status_code)

def not_found(message: str) -> Response:
    return response_error(message, status_code=status.HTTP_404_NOT_FOUND)
