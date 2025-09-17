from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from .models import Article, Categorie
from .forms import ArticleForm


@login_required
def ajouter_article(request):
    """Vue pour ajouter un nouvel article"""
    
    if request.method == 'POST':
        # Récupération des données du formulaire
        titre = request.POST.get('titre')
        categorie_id = request.POST.get('categorie')
        fichier_pdf = request.FILES.get('fichier_pdf')
        image_couverture = request.FILES.get('image_couverture')
        
        # Validation des données
        if not titre:
            messages.error(request, 'Le titre est requis.')
            return render(request, 'articles/ajouter_article.html', {
                'categories': Categorie.objects.all()
            })
        
        if not categorie_id:
            messages.error(request, 'Veuillez sélectionner une catégorie.')
            return render(request, 'articles/ajouter_article.html', {
                'categories': Categorie.objects.all()
            })
        
        try:
            # Récupération de la catégorie
            categorie = Categorie.objects.get(id=categorie_id)
            
            # Création de l'article
            article = Article(
                titre=titre,
                categorie=categorie,
                auteur=request.user  # L'utilisateur connecté devient l'auteur
            )
            
            # Ajout du fichier PDF si fourni
            if fichier_pdf:
                # Vérification du type de fichier
                if not fichier_pdf.name.endswith('.pdf'):
                    messages.error(request, 'Seuls les fichiers PDF sont acceptés.')
                    return render(request, 'articles/ajouter_article.html', {
                        'categories': Categorie.objects.all()
                    })
                article.fichier_pdf = fichier_pdf
            
            # Ajout de l'image de couverture si fournie
            if image_couverture:
                # Vérification du type d'image
                allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
                if not any(image_couverture.name.lower().endswith(ext) for ext in allowed_extensions):
                    messages.error(request, 'Format d\'image non supporté. Utilisez JPG, PNG, GIF ou WebP.')
                    return render(request, 'articles/ajouter_article.html', {
                        'categories': Categorie.objects.all()
                    })
                article.image_couverture = image_couverture
            
            # Sauvegarde de l'article
            article.save()
            
            messages.success(request, 'Article ajouté avec succès!')
            return redirect('detail_article', pk=article.pk)
            
        except Categorie.DoesNotExist:
            messages.error(request, 'Catégorie invalide.')
            return render(request, 'articles/ajouter_article.html', {
                'categories': Categorie.objects.all()
            })
        except Exception as e:
            messages.error(request, f'Erreur lors de l\'ajout de l\'article: {str(e)}')
            return render(request, 'articles/ajouter_article.html', {
                'categories': Categorie.objects.all()
            })
    
    else:
        # Affichage du formulaire vide pour GET request
        return render(request, 'articles/ajouter_article.html', {
            'categories': Categorie.objects.all()
        })


# Vue alternative utilisant Django Forms (recommandée)
@login_required
def ajouter_article_avec_form(request):
    """Vue pour ajouter un nouvel article en utilisant Django Forms"""
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.auteur = request.user
            article.save()
            messages.success(request, 'Article ajouté avec succès!')
            return redirect('detail_article', pk=article.pk)
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = ArticleForm()
    
    return render(request, 'articles/ajouter_article.html', {
        'form': form,
        'categories': Categorie.objects.all()
    })


# Vue pour la liste des articles (bonus)
def liste_articles(request):
    """Vue pour afficher la liste des articles"""
    articles = Article.objects.all().order_by('-date_creation')
    return render(request, 'articles/liste_articles.html', {
        'articles': articles
    })


# Vue pour les détails d'un article (bonus)
def detail_article(request, pk):
    """Vue pour afficher les détails d'un article"""
    try:
        article = Article.objects.get(pk=pk)
        return render(request, 'articles/detail_article.html', {
            'article': article
        })
    except Article.DoesNotExist:
        messages.error(request, 'Article non trouvé.')
        return redirect('liste_articles')

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.db import IntegrityError
import re

def creer_compte(request):
    """Vue pour créer un nouveau compte utilisateur"""
    
    if request.method == 'POST':
        # Récupération des données du formulaire
        nom = request.POST.get('nom', '').strip()
        prenom = request.POST.get('prenom', '').strip()
        email = request.POST.get('email', '').strip()
        mot_de_passe = request.POST.get('mot_de_passe', '')
        confirmer_mot_de_passe = request.POST.get('confirmer_mot_de_passe', '')
        
        # Dictionnaire pour stocker les données en cas d'erreur
        form_data = {
            'nom': nom,
            'prenom': prenom,
            'email': email,
        }
        
        # Validation des champs requis
        errors = []
        
        if not nom:
            errors.append('Le nom est requis.')
        
        if not prenom:
            errors.append('Le prénom est requis.')
        
        if not email:
            errors.append('L\'email est requis.')
        else:
            # Validation du format email
            try:
                validate_email(email)
            except ValidationError:
                errors.append('Format d\'email invalide.')
        
        if not mot_de_passe:
            errors.append('Le mot de passe est requis.')
        else:
            # Validation de la longueur du mot de passe
            if len(mot_de_passe) < 6:
                errors.append('Le mot de passe doit contenir au moins 6 caractères.')
            
            # Validation de la complexité du mot de passe (optionnel)
            if not re.search(r'[A-Za-z]', mot_de_passe) or not re.search(r'[0-9]', mot_de_passe):
                errors.append('Le mot de passe doit contenir au moins une lettre et un chiffre.')
        
        if not confirmer_mot_de_passe:
            errors.append('La confirmation du mot de passe est requise.')
        elif mot_de_passe != confirmer_mot_de_passe:
            errors.append('Les mots de passe ne correspondent pas.')
        
        # Vérification si l'email existe déjà
        if email and User.objects.filter(email=email).exists():
            errors.append('Un compte avec cet email existe déjà.')
        
        # Si des erreurs existent, retourner le formulaire avec les erreurs
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'accounts/creer_compte.html', {'form_data': form_data})
        
        try:
            # Création de l'utilisateur
            user = User.objects.create_user(
                username=email,  # Utiliser l'email comme username
                email=email,
                password=mot_de_passe,
                first_name=prenom,
                last_name=nom
            )
            
            # Connexion automatique après inscription
            user = authenticate(username=email, password=mot_de_passe)
            if user is not None:
                login(request, user)
                messages.success(request, f'Compte créé avec succès! Bienvenue {prenom}!')
                return redirect('dashboard')  # Rediriger vers le tableau de bord
            else:
                messages.success(request, 'Compte créé avec succès! Veuillez vous connecter.')
                return redirect('se_connecter')
                
        except IntegrityError:
            messages.error(request, 'Une erreur est survenue lors de la création du compte.')
            return render(request, 'accounts/creer_compte.html', {'form_data': form_data})
        except Exception as e:
            messages.error(request, f'Erreur inattendue: {str(e)}')
            return render(request, 'accounts/creer_compte.html', {'form_data': form_data})
    
    else:
        # Affichage du formulaire vide pour GET request
        return render(request, 'accounts/creer_compte.html')


# Vue alternative utilisant Django Forms (recommandée)
from django.contrib.auth.forms import UserCreationForm
from django import forms

class CustomUserCreationForm(UserCreationForm):
    """Formulaire personnalisé pour la création d'utilisateur"""
    nom = forms.CharField(max_length=150, required=True)
    prenom = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ("nom", "prenom", "email", "password1", "password2")
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Un compte avec cet email existe déjà.")
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.username = self.cleaned_data["email"]  # Utiliser l'email comme username
        user.first_name = self.cleaned_data["prenom"]
        user.last_name = self.cleaned_data["nom"]
        if commit:
            user.save()
        return user


def creer_compte_avec_form(request):
    """Vue pour créer un compte en utilisant Django Forms"""
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Connexion automatique
            username = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Compte créé avec succès! Bienvenue {user.first_name}!')
                return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/creer_compte.html', {'form': form})


# Vue de connexion (bonus)
from django.contrib.auth import authenticate, login

def se_connecter(request):
    """Vue pour se connecter"""
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        mot_de_passe = request.POST.get('mot_de_passe', '')
        
        if not email or not mot_de_passe:
            messages.error(request, 'Veuillez remplir tous les champs.')
            return render(request, 'accounts/se_connecter.html', {'email': email})
        
        # Authentification
        user = authenticate(request, username=email, password=mot_de_passe)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenue {user.first_name}!')
            # Rediriger vers la page demandée ou dashboard
            next_page = request.GET.get('next', 'dashboard')
            return redirect(next_page)
        else:
            messages.error(request, 'Email ou mot de passe incorrect.')
            return render(request, 'accounts/se_connecter.html', {'email': email})
    
    else:
        return render(request, 'accounts/se_connecter.html')


# Vue de déconnexion (bonus)
from django.contrib.auth import logout

def se_deconnecter(request):
    """Vue pour se déconnecter"""
    logout(request)
    messages.success(request, 'Vous avez été déconnecté avec succès.')
    return redirect('se_connecter')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

def connexion(request):
    """Vue pour la connexion utilisateur"""
    
    if request.method == 'POST':
        # Récupération des données du formulaire
        email = request.POST.get('email', '').strip()
        mot_de_passe = request.POST.get('mot_de_passe', '')
        afficher_mot_de_passe = request.POST.get('afficher_mot_de_passe')
        
        # Validation des champs requis
        errors = []
        
        if not email:
            errors.append('L\'email est requis.')
        else:
            # Validation du format email
            try:
                validate_email(email)
            except ValidationError:
                errors.append('Format d\'email invalide.')
        
        if not mot_de_passe:
            errors.append('Le mot de passe est requis.')
        
        # Si des erreurs existent, retourner le formulaire avec les erreurs
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'accounts/connexion.html', {
                'email': email,
                'afficher_mot_de_passe': afficher_mot_de_passe
            })
        
        # Tentative d'authentification
        user = authenticate(request, username=email, password=mot_de_passe)
        
        if user is not None:
            if user.is_active:
                # Connexion réussie
                login(request, user)
                messages.success(request, f'Bienvenue {user.first_name or user.username}!')
                
                # Redirection vers la page demandée ou dashboard par défaut
                next_page = request.GET.get('next')
                if next_page:
                    return redirect(next_page)
                else:
                    return redirect('dashboard')  # ou 'home' selon votre configuration
            else:
                messages.error(request, 'Votre compte est désactivé.')
                return render(request, 'accounts/connexion.html', {
                    'email': email,
                    'afficher_mot_de_passe': afficher_mot_de_passe
                })
        else:
            # Échec de l'authentification
            messages.error(request, 'Email ou mot de passe incorrect.')
            return render(request, 'accounts/connexion.html', {
                'email': email,
                'afficher_mot_de_passe': afficher_mot_de_passe
            })
    
    else:
        # Vérifier si l'utilisateur est déjà connecté
        if request.user.is_authenticated:
            return redirect('dashboard')
        
        # Affichage du formulaire vide pour GET request
        return render(request, 'accounts/connexion.html')


# Vue alternative utilisant Django AuthenticationForm
from django.contrib.auth.forms import AuthenticationForm
from django import forms

class CustomAuthenticationForm(AuthenticationForm):
    """Formulaire personnalisé pour la connexion"""
    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'placeholder': 'exemple@email.com',
            'class': 'form-control'
        })
    )
    password = forms.CharField(
        label='Mot de passe',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Votre mot de passe',
            'class': 'form-control'
        })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Personnaliser les messages d'erreur
        self.error_messages['invalid_login'] = 'Email ou mot de passe incorrect.'
        self.error_messages['inactive'] = 'Ce compte est inactif.'


def connexion_avec_form(request):
    """Vue pour la connexion en utilisant Django Forms"""
    
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=email, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Bienvenue {user.first_name or user.username}!')
                
                # Redirection
                next_page = request.GET.get('next', 'dashboard')
                return redirect(next_page)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'accounts/connexion.html', {'form': form})


# Vue pour la déconnexion
from django.contrib.auth import logout

def deconnexion(request):
    """Vue pour déconnecter l'utilisateur"""
    if request.user.is_authenticated:
        user_name = request.user.first_name or request.user.username
        logout(request)
        messages.success(request, f'Au revoir {user_name}! Vous avez été déconnecté.')
    return redirect('connexion')


# Vue pour la réinitialisation du mot de passe (bonus)
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings

def mot_de_passe_oublie(request):
    """Vue pour demander la réinitialisation du mot de passe"""
    
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        
        if not email:
            messages.error(request, 'Veuillez saisir votre email.')
            return render(request, 'accounts/mot_de_passe_oublie.html')
        
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, 'Format d\'email invalide.')
            return render(request, 'accounts/mot_de_passe_oublie.html', {'email': email})
        
        try:
            user = User.objects.get(email=email)
            
            # Génération du token de réinitialisation
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            
            # Création du lien de réinitialisation
            reset_link = request.build_absolute_uri(
                f'/reset-password/{uid}/{token}/'
            )
            
            # Envoi de l'email (optionnel - nécessite configuration SMTP)
            subject = 'Réinitialisation de votre mot de passe'
            message = f'Cliquez sur ce lien pour réinitialiser votre mot de passe: {reset_link}'
            
            try:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [email],
                    fail_silently=False,
                )
                messages.success(request, 'Un email de réinitialisation a été envoyé.')
            except Exception as e:
                messages.info(request, f'Lien de réinitialisation: {reset_link}')
            
        except User.DoesNotExist:
            # Ne pas révéler si l'email existe ou non pour des raisons de sécurité
            messages.success(request, 'Si cet email existe, un lien de réinitialisation a été envoyé.')
        
        return redirect('connexion')
    
    else:
        return render(request, 'accounts/mot_de_passe_oublie.html')


# Vue de vérification d'authentification (utilitaire)
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

@login_required
def verifier_session(request):
    """Vue pour vérifier si l'utilisateur est toujours connecté (AJAX)"""
    return JsonResponse({
        'authenticated': True,
        'user': {
            'id': request.user.id,
            'email': request.user.email,
            'nom': request.user.last_name,
            'prenom': request.user.first_name
        }
    })


# Vue du dashboard (exemple)
@login_required
def dashboard(request):
    """Vue du tableau de bord après connexion"""
    return render(request, 'dashboard.html', {
        'user': request.user
    })

