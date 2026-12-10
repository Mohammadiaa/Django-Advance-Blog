from rest_framework import generics
from .serializers import RegistrationSerializer
from rest_framework import generics, status
from rest_framework.response import Response

class RegistrationApiView(generics.GenericAPIView):
    serializer_class = RegistrationSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            data = {
                'email': serializer.validated_data['email']
            }
            return Response(serializer.data, status=status.HTTP_201_CREATED)