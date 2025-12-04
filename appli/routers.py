from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (
    RecetteViewset, IngredientViewset, 
    EtapePreparationViewset, NotationViewset,
    ServeurViewset, UserViewSet
)

router = DefaultRouter()
router.register('recettes', RecetteViewset, basename='recettes')
router.register('ingredients', IngredientViewset, basename='ingredients')
router.register('etapes', EtapePreparationViewset, basename='etapes')
router.register('notations', NotationViewset, basename='notations')
router.register('serveurs', ServeurViewset, basename='serveurs')
router.register('users', UserViewSet, basename='users')

urlpatterns = [
    path('', include(router.urls)),
]
