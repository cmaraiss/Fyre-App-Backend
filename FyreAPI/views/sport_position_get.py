from rest_framework import generics
from ..models.sport_position import SportPosition
from ..serializers import SportPositionSerializer

class SportPositionGetView(generics.RetrieveUpdateAPIView):
    queryset = SportPosition.objects.all()
    serializer_class = SportPositionSerializer
