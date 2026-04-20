from rest_framework import generics
from ..models.career_tree import CareerTree
from ..serializers import CareerTreeSerializer

class CareerTreeAllGetView(generics.ListAPIView):
    queryset = CareerTree.objects.all()
    serializer_class = CareerTreeSerializer
