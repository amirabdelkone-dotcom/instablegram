from django.shortcuts import render


def index(request):
    return render(request, 'index.html')

def form(request):
    return render(request, 'form.html')

from django.shortcuts import render, get_object_or_404
from django.http import FileResponse
from .models import Inscription  # Assure-toi que ton modèle s'appelle bien Inscription
import os

def confirm(request):
    if request.method == 'POST':
        # Récupération des données du formulaire
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        from datetime import datetime

        annee = request.POST.get('annee')
        mois = request.POST.get('mois')
        jour = request.POST.get('jour')
        try:
            date_naissance = datetime(int(annee), int(mois), int(jour)).date()
        except (ValueError, TypeError):
            date_naissance = None  # ou une valeur par défaut

        sexe = request.POST.get('sexe')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        adresse = request.POST.get('adresse')
        ville = request.POST.get('ville')
        pays = request.POST.get('pays')
        situation = request.POST.get('situation')
        nationalite = request.POST.get('nationalite')

        # Enregistrement dans la base de données
        inscription = Inscription.objects.create(
            nom=nom,
            prenom=prenom,
            date_naissance=date_naissance,
            sexe=sexe,
            email=email,
            telephone=telephone,
            adresse=adresse,
            ville=ville,
            pays=pays,
            situation=situation,
            nationalite=nationalite,
        )

        # Envoi des données à la page de confirmation
        return render(request, 'confirm.html', {
            'nom': nom,
            'prenom': prenom,
            'inscription_id': inscription.id,  # <-- très important
        })
    else:
        return render(request, 'confirm.html')


import os
from django.http import FileResponse
from django.shortcuts import get_object_or_404
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from .models import Inscription


def telecharger_recu(request, inscription_id):
    """
    Génère ou télécharge le reçu PDF d'une inscription.
    """
    inscription = get_object_or_404(Inscription, id=inscription_id)

    # Créer le dossier s’il n’existe pas
    dossier_recu = 'media/recus'
    os.makedirs(dossier_recu, exist_ok=True)

    # Chemin du fichier
    filepath = os.path.join(dossier_recu, f"recu_{inscription.id}.pdf")

    # Si le PDF n’existe pas, on le crée
    if not os.path.exists(filepath):
        c = canvas.Canvas(filepath, pagesize=A4)
        largeur, hauteur = A4

        # --- Titre ---
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(largeur / 2, hauteur - 100, "REÇU D'INSCRIPTION")

        # --- Informations ---
        c.setFont("Helvetica", 12)
        y = hauteur - 150
        lignes = [
            f"Nom : {inscription.nom}",
            f"Prénom : {inscription.prenom}",
            f"Date de naissance : {inscription.date_naissance.strftime('%d/%m/%Y') if inscription.date_naissance else 'Non renseignée'}",
            f"Sexe : {inscription.sexe or 'Non renseigné'}",
            f"Email : {inscription.email or 'Non renseigné'}",
            f"Téléphone : {inscription.telephone or 'Non renseigné'}",
            f"Adresse : {inscription.adresse or 'Non renseignée'}",
            f"Ville : {inscription.ville or 'Non renseignée'}",
            f"Pays : {inscription.pays or 'Non renseigné'}",
            f"Situation : {inscription.situation or 'Non renseignée'}",
            f"Nationalité : {inscription.nationalite or 'Non renseignée'}",
            f"Date d'inscription : {inscription.date_inscription.strftime('%d/%m/%Y à %H:%M')}",
        ]

        for ligne in lignes:
            c.drawString(100, y, ligne)
            y -= 25

        # --- Pied de page ---
        c.setFont("Helvetica-Oblique", 10)
        c.drawCentredString(largeur / 2, 50, "Merci pour votre inscription !")

        c.save()

    # --- Téléchargement du fichier ---
    return FileResponse(open(filepath, 'rb'), as_attachment=True, filename=f"recu_{inscription.nom}.pdf")
