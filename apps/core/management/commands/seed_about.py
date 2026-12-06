from django.core.management.base import BaseCommand

from apps.company.models import AboutItem, SiteSettings

ABOUT_TEXT = (
    "ALLIAGE SERVICES CONGO SARL est une société multiservices spécialisée dans les "
    "solutions techniques, numériques, industrielles et les services aux entreprises.\n\n"
    "Nous accompagnons nos clients dans la conception, la réalisation, l'exploitation et "
    "la maintenance de leurs infrastructures grâce à une offre complète couvrant la "
    "sécurité électronique, l'informatique, l'énergie solaire, l'électricité, le BTP, la "
    "maintenance industrielle, la logistique et les services généraux.\n\n"
    "Notre objectif est d'offrir des solutions fiables, innovantes et adaptées aux "
    "exigences de chaque client."
)
MISSION = (
    "Fournir à nos clients des solutions techniques, numériques et industrielles "
    "performantes qui améliorent leur sécurité, leur productivité et leur compétitivité."
)
VISION = (
    "Devenir un acteur de référence en Afrique centrale dans les domaines de l'ingénierie, "
    "de la sécurité, du numérique, de l'énergie et des services aux entreprises."
)

ITEMS = {
    "domain": [
        ("Sécurité électronique", ""),
        ("Informatique et transformation numérique", ""),
        ("Développement de logiciels et applications métier", ""),
        ("Création de sites web professionnels", ""),
        ("Réseaux informatiques et Microsoft 365", ""),
        ("Électricité bâtiment et industrielle", ""),
        ("Énergie solaire photovoltaïque", ""),
        ("Maintenance industrielle", ""),
        ("Froid et climatisation", ""),
        ("Plomberie", ""),
        ("Conception et fabrication d'équipements techniques", ""),
        ("Bâtiment et Travaux Publics (BTP)", ""),
        ("Logistique et transport", ""),
        ("Mise à disposition de personnel qualifié", ""),
        ("Sous-traitance de services généraux", ""),
        ("Achat, vente et location de matériels et équipements", ""),
        ("Études techniques et dimensionnement", ""),
    ],
    "why": [
        ("Équipe multidisciplinaire qualifiée", "fa-solid fa-people-group"),
        ("Accompagnement de bout en bout des projets", "fa-solid fa-handshake"),
        ("Réactivité et proximité", "fa-solid fa-bolt"),
        ("Solutions adaptées aux réalités du marché congolais", "fa-solid fa-earth-africa"),
        ("Respect des normes de qualité et de sécurité", "fa-solid fa-shield-halved"),
        ("Un interlocuteur unique pour plusieurs métiers", "fa-solid fa-user-check"),
    ],
    "client": [
        ("Entreprises privées", ""), ("Industries", ""), ("Sociétés pétrolières", ""),
        ("Administrations publiques", ""), ("Banques", ""),
        ("Écoles et universités", ""), ("Hôpitaux et cliniques", ""),
        ("Hôtels et restaurants", ""), ("Chantiers BTP", ""), ("Particuliers", ""),
    ],
    "value": [
        ("Professionnalisme", "fa-solid fa-briefcase"),
        ("Innovation", "fa-solid fa-lightbulb"),
        ("Intégrité", "fa-solid fa-scale-balanced"),
        ("Excellence", "fa-solid fa-award"),
        ("Sécurité", "fa-solid fa-lock"),
        ("Satisfaction client", "fa-solid fa-face-smile"),
    ],
}


class Command(BaseCommand):
    help = "Remplit la page À propos avec le texte de la présentation du client"

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true",
                            help="Remplace le contenu existant")

    def handle(self, *args, **options):
        force = options["force"]
        site = SiteSettings.load()
        for field, value in (("about_text", ABOUT_TEXT), ("mission", MISSION), ("vision", VISION)):
            if force or not getattr(site, field):
                setattr(site, field, value)
        site.save()

        if AboutItem.objects.exists() and not force:
            self.stdout.write("Éléments déjà présents, rien à faire (--force pour remplacer).")
            return
        AboutItem.objects.all().delete()
        for kind, rows in ITEMS.items():
            AboutItem.objects.bulk_create(
                AboutItem(kind=kind, title=title, icon=icon, order=i)
                for i, (title, icon) in enumerate(rows)
            )
        self.stdout.write(self.style.SUCCESS("Page À propos remplie"))
