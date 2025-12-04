from rest_framework.viewsets import ModelViewSet
from .models import Recette, Ingredient, EtapePreparation, Notation, Serveur
from .serializer import (
    RecetteSerializer, IngredientSerializer, 
    EtapePreparationSerializer, NotationSerializer,
    ServeurSerializer
)
from rest_framework.permissions import IsAuthenticated,IsAdminUser
class RecetteViewset(ModelViewSet):
    queryset = Recette.objects.all()
    serializer_class = RecetteSerializer
    permission_classes = [IsAuthenticated,IsAdminUser]

class IngredientViewset(ModelViewSet):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer

class EtapePreparationViewset(ModelViewSet):
    queryset = EtapePreparation.objects.all()
    serializer_class = EtapePreparationSerializer

class NotationViewset(ModelViewSet):
    queryset = Notation.objects.all()
    serializer_class = NotationSerializer

class ServeurViewset(ModelViewSet):
    queryset = Serveur.objects.all()
    serializer_class = ServeurSerializer
