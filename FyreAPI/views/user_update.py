from rest_framework import generics
from ..serializers import UserUpdateSerializer
from ..models import CustomUser

class UserUpdateView(generics.RetrieveUpdateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserUpdateSerializer
