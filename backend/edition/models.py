from django.db import models

# Create your models here.
class MaisonEdition(models.Model):
    id_maisonedition = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    telephone = models.CharField(max_length=20)  # mieux que int pour gérer les indicatifs
    ville = models.CharField(max_length=100)
    logo_entreprise = models.ImageField(upload_to='logos/', null=True, blank=True)
    categorie_editoriale = models.CharField(max_length=100)

    def _str_(self):
        return self.nom 

class Personnel(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    maison_edition = models.ForeignKey(MaisonEdition, on_delete=models.CASCADE, related_name="personnels")


    def __str__(self):
        return f"{self.nom} {self.prenom}"
    
class Abonnement(models.Model):
        id_abonnement = models.AutoField(primary_key=True)
        utilisateur = models.ForeignKey("Personnel", on_delete=models.CASCADE, related_name="abonnements")
        maison_edition = models.ForeignKey("MaisonEdition", on_delete=models.CASCADE, related_name="abonnements")
        periode = models.CharField(max_length=50)  # ex : mensuel, annuel
        date_debut = models.DateField()
        date_fin = models.DateField()
        prix = models.DecimalField(max_digits=10, decimal_places=2)

        def __str__(self):
             return f"Abonnement {self.periode} - {self.utilisateur.nom} {self.utilisateur.prenom}"

class Article(models.Model):
    id_article = models.AutoField(primary_key=True)
    titre = models.CharField(max_length=255)
    contenu = models.TextField()
    date_publication = models.DateField(auto_now_add=True)  # publié automatiquement à la création
    categorie = models.CharField(max_length=100)
    auteur = models.CharField(max_length=100)  # ou ForeignKey vers Personnel
    image = models.ImageField(upload_to='articles/', null=True, blank=True)
    maison_edition = models.ForeignKey("MaisonEdition", on_delete=models.CASCADE, related_name="articles")

    def __str__(self):
        return f"{self.titre} - {self.maison_edition.nom}"

class Paiements(models.Model):
    id_paiement = models.AutoField(primary_key=True)
    maison_edition = models.ForeignKey("MaisonEdition", on_delete=models.CASCADE, related_name="paiements")
    utilisateur_vendeur = models.ForeignKey("Utilisateur", on_delete=models.CASCADE, related_name="ventes")
    article_vendu = models.ForeignKey("Article", on_delete=models.CASCADE, related_name="paiements")
    date_paiement = models.DateField()
    message_paiement = models.TextField(null=True, blank=True)
    
    # Champs supplémentaires utiles
    montant = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    statut = models.CharField(max_length=50, choices=[
        ('pending', 'En attente'),
        ('completed', 'Complété'),
        ('failed', 'Échoué'),
    ], default='pending')

    class Meta:
        verbose_name = "Paiement"
        verbose_name_plural = "Paiements"

    def __str__(self):
        return f"Paiement #{self.id_paiement} - {self.article_vendu.titre}"

class Utilisateur(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)  # Utilisation d'EmailField pour validation automatique
    motdepasse = models.CharField(max_length=255)  # Pensez à hasher le mot de passe

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.email})"