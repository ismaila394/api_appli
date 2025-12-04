from django.contrib import admin
from .models import Recette, Ingredient, EtapePreparation, Notation,Serveur

@admin.register(Recette)
class RecetteAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'duree', 'created_at')
    search_fields = ('title', 'description', 'author__username')
    list_filter = ('created_at', 'duree')
@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'recette')
    search_fields = ('name', 'recette__title')
@admin.register(EtapePreparation)
class EtapePreparationAdmin(admin.ModelAdmin):
    list_display = ('recette', 'etape_numero')
    search_fields = ('recette__title',)
@admin.register(Notation)
class NotationAdmin(admin.ModelAdmin):  
    list_display = ('recette', 'user', 'score', 'created_at')
    search_fields = ('recette__title', 'user__username')
    list_filter = ('score', 'created_at')
@admin.register(Serveur)
class ServeurAdmin(admin.ModelAdmin):   
    list_display = ('name', 'age', 'localite')
    search_fields = ('name', 'localite')
