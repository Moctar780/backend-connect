from django.db import models

# Create your models here.
class Utilisateur(models.Model):
    type_compt =    models.BooleanField()
    first_name = models.CharField(max_length=30)
    name = models.CharField(max_length=30)
    position = models.CharField(max_length=50)
    photo    = models.ImageField()
    
    
class Produit (models.Model):
    
    # Nom du Produit
    name = models.CharField(max_length=30)
    
    # Description du produit
    description= models.CharField(max_length=100)
    
    # disponibilite du produit
    state = models.BooleanField()
    
    # ressource du produit[ image, video ]
    ressource = models.FilePathField()
    
    # Date de Creation du Produit
    
class Acheteur(Utilisateur):
    
    list_de_commade = models.ForeignKey(Produit, on_delete=models.CASCADE)

class Vendeur(Utilisateur):
    liste_de_produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    