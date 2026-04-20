from rest_framework import generics
from ..models.user_type import UserType
from ..serializers import UserTypeSerializer

class UserTypeGetView(generics.RetrieveAPIView):
    queryset = UserType.objects.all()
    serializer_class = UserTypeSerializer
