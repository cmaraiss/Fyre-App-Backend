from rest_framework import generics
from ..models.career_tree import CareerTree
from ..serializers import CareerTreeSerializer

class CareerTreeGetView(generics.RetrieveUpdateAPIView):
    queryset = CareerTree.objects.all()
    serializer_class = CareerTreeSerializer
