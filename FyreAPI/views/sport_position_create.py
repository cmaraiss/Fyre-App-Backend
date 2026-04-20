from rest_framework import generics
from ..models.sport_position import SportPosition
from ..serializers import SportPositionSerializer

class SportPositionListCreateView(generics.ListCreateAPIView):
    queryset = SportPosition.objects.all()
    serializer_class = SportPositionSerializer
