from django.core.management.base import BaseCommand
from apps.services.models import Service

DATA = [
    ("Sécurité électronique", "securite-electronique", "fa-solid fa-shield-halved",
     "Vidéosurveillance, contrôle d'accès, alarmes et systèmes de sécurité.", True),
    ("Informatique & Microsoft 365", "informatique-microsoft-365", "fa-solid fa-laptop",
     "Conseil, installation, support et solutions collaboratives.", True),
    ("Logiciels & sites web", "logiciels-sites-web", "fa-solid fa-code",
     "Développement sur mesure et solutions digitales.", True),
    ("Électricité & énergie solaire", "electricite-energie-solaire", "fa-solid fa-solar-panel",
     "Installations électriques et solutions solaires durables.", True),
    ("Maintenance & ingénierie", "maintenance-ingenierie", "fa-solid fa-gear",
     "Entretien, dépannage et optimisation de vos équipements.", True),
    ("Plomberie & climatisation", "plomberie-climatisation", "fa-solid fa-fan",
     "Installation et maintenance de vos réseaux sanitaires et de climatisation.", True),
    ("Bâtiment & travaux publics", "batiment-travaux-publics", "fa-solid fa-building",
     "Construction, rénovation et aménagement d'infrastructures.", True),
    ("Logistique & services généraux", "logistique-services-generaux", "fa-solid fa-truck",
     "Appui logistique et gestion de services pour votre activité.", True),
    ("Mise à disposition de personnel", "mise-a-disposition-personnel", "fa-solid fa-users",
     "Techniciens, agents d'entretien et personnel qualifié à votre disposition.", False),
]


class Command(BaseCommand):
    help = "Crée les services de base d'ASC (sans écraser l'existant)"

    def handle(self, *args, **options):
        for i, (title, slug, icon, summary, home) in enumerate(DATA, start=1):
            Service.objects.get_or_create(slug=slug, defaults=dict(
                title=title, icon=icon, summary=summary, order=i,
                show_on_home=home, is_active=True))
        self.stdout.write(self.style.SUCCESS("Services créés"))