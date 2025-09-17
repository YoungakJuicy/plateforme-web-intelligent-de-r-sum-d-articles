from rest_framework import serializers
from .models import Article
from .models import MaisonEdition
from .models import Personnel
from .models import Abonnement
from .models import Paiements
from .models import Utilisateur
class ArticleSerializers(serializers.ModelSerializer):
    class Meta:
        model=Article
        fields = ['id','titre','contenu','categorie','auteur','image','maison_edition']
        read_only_fields=['id','date_publication']

class MaisonEditionSerializers(serializers.ModelSerializer):
    class Meta:
        model=MaisonEdition
        fields = ['id','nom','prenom','telephone','ville','logo_entreprise','categorie_editoriale']
        read_only_fields=['id']

class PersonnelSerializers(serializers.ModelSerializer):
    class Meta:
        model=Personnel
        fields = ['nom','prenom','email','telephone','maison_edition']
        read_only_fields=['id']

class AbonnementSerializers(serializers.ModelSerializer):
    class Meta:
        model=Abonnement
        fields = ['id','utilisateur','maison_edition','date_debut','date_fin','prix']
        read_only_fields=['id']

class PaiementsSerializers(serializers.ModelSerializer):
    class Meta:
        model=Paiements
        fields = ['id','maison_edition','utilisateur_vendu','article_vendu','message_paiement']
        read_only_fields=['id','date_paiement']

class UtilisateurSerializers(serializers.ModelSerializer):
    class Meta:
        model=Utilisateur
        fields = ['nom','prenom','email','motdepasse']
        read_only_fields=['id']

