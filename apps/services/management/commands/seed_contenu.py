from django.core.management.base import BaseCommand

from apps.services.models import ChecklistItem, Service

CONTENT = [
    {
        "slugs": ["microsoft-365", "informatique-microsoft-365"],
        "fields": {
            "slug": "microsoft-365",
            "title": "Microsoft 365",
            "icon": "fa-solid fa-laptop",
            "summary": "Conseil, installation, support et solutions collaboratives.",
            "tagline": "Simplifiez votre informatique",
            "hero_text": "Des solutions fiables et sécurisées pour une entreprise plus performante.",
            "presentation": (
                "Nous accompagnons les entreprises dans la mise en place, la gestion et la "
                "sécurisation de leur environnement informatique. Installation de postes de "
                "travail, maintenance informatique, messagerie professionnelle Microsoft 365, "
                "Teams, SharePoint, OneDrive, sauvegarde des données et assistance technique."
            ),
            "checklist_title": "Services inclus",
        },
        "items": [
            "Installation et configuration de PC et serveurs",
            "Maintenance et dépannage informatique",
            "Mise en place de Microsoft 365",
            "Création et gestion des adresses e-mail professionnelles",
            "Microsoft Teams pour la collaboration",
            "OneDrive et SharePoint pour le partage de fichiers",
            "Sécurisation des données et des comptes",
            "Sauvegarde et récupération des données",
            "Support technique à distance et sur site",
        ],
    },
    {
        "slugs": ["mise-a-disposition-personnel"],
        "fields": {
            "tagline": "Les compétences pour vos projets",
            "hero_image": "",
            "presentation": (
                "ASC - Alliage Services Congo met à votre disposition du personnel compétent "
                "pour répondre à vos besoins temporaires ou permanents. Nous sélectionnons des "
                "profils adaptés à vos activités afin de renforcer vos équipes rapidement et "
                "efficacement."
            ),
            "checklist_title": "Domaines de mise à disposition",
        },
        "items": [
            "Techniciens informatiques",
            "Techniciens en vidéosurveillance et sécurité électronique",
            "Agents administratifs",
            "Réceptionnistes et assistants de bureau",
            "Agents de maintenance",
            "Chauffeurs",
            "Manœuvres et ouvriers qualifiés",
            "Personnel de soutien aux entreprises",
        ],
    },
    {
        "slugs": ["hygiene-nettoyage-entretien"],
        "fields": {
            "slug": "hygiene-nettoyage-entretien",
            "title": "Hygiène, nettoyage & entretien",
            "icon": "fa-solid fa-broom",
            "summary": "Nettoyage et entretien de bureaux, locaux, résidences et sites industriels.",
            "tagline": "Un environnement propre, sain et accueillant",
            "presentation": (
                "Nous assurons le nettoyage et l'entretien de bureaux, locaux commerciaux, "
                "résidences, sites industriels et espaces professionnels afin de garantir un "
                "environnement propre, sain et accueillant."
            ),
            "checklist_title": "Prestations incluses",
            "show_on_home": False,
            "order": 10,
        },
        "items": [
            "Nettoyage de bureaux",
            "Entretien des locaux professionnels",
            "Nettoyage après travaux",
            "Désinfection des espaces",
            "Entretien des vitres",
            "Gestion de la propreté des parties communes",
            "Fourniture de consommables sanitaires",
        ],
    },
]


class Command(BaseCommand):
    help = "Applique les modifications demandées par le client"

    def handle(self, *args, **options):
        for c in CONTENT:
            service = Service.objects.filter(slug__in=c["slugs"]).first() or Service()
            for field, value in c["fields"].items():
                setattr(service, field, value)
            service.save()
            service.checklist.all().delete()
            ChecklistItem.objects.bulk_create(
                ChecklistItem(service=service, text=text, order=i)
                for i, text in enumerate(c["items"])
            )
            self.stdout.write(f"OK : {service.title}")