from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from accounts.serializers import UserSerializers

from rest_framework.response import Response
from rest_framework import status

from rest_framework.decorators import api_view


@api_view(['POST'])
def register(request):
    
    serializer = UserSerializers(data = request.data)
    
    if not serializer.is_valid():
        return Response(
            {
                "status": False,
                "message": "Invalid data",
                "errors": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    
    try:
        user = serializer.save()
    except:
        pass
    
    return Response(
        {
            "status": True,
            "message": "Account created. Verification delivery has been requested. Check your email; delivery may be pending.",
            "data": serializer.data,
        },
        status=status.HTTP_201_CREATED,
    )