import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.services.models import Benefit, FAQ, ProcessStep, Service, SubService

SRC = Path(settings.BASE_DIR) / "seed_images"


def copy_image(filename, folder):
    """Copie une image de seed_images/ vers media/<folder>/ et renvoie son chemin."""
    if not filename or not (SRC / filename).exists():
        return ""
    dest = Path(settings.MEDIA_ROOT) / folder
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy(SRC / filename, dest / filename)
    return f"{folder}/{filename}"


PAGES = [
    {
        "slug": "microsoft-365",
        "fields": {
            "benefits_title": "Des solutions pour une |informatique sereine",
            "benefits_subtitle": "Un accompagnement complet pour simplifier la gestion de votre système d'information.",
            "solutions_title": "Nos prestations |en informatique",
            "solutions_subtitle": "Des services complets pour répondre à vos besoins.",
            "steps_title": "Une méthode |simple et efficace",
            "steps_subtitle": "Un accompagnement clair, de l'analyse à la mise en œuvre.",
            "cta_title": "Parlons de votre projet informatique",
            "cta_text": "Une équipe à votre écoute pour étudier vos besoins et vous proposer la meilleure solution.",
        },
        "benefits": [
            ("Une meilleure collaboration", "Des outils pour travailler et partager en toute simplicité.", "fa-solid fa-user-group"),
            ("Une continuité assurée", "Des solutions fiables pour protéger vos données et maintenir votre activité.", "fa-solid fa-shield-halved"),
            ("Un accompagnement de proximité", "Des conseils et un support adaptés à vos besoins.", "fa-solid fa-headset"),
        ],
        "subservices": [
            ("Réseaux informatiques", "Installation et configuration de vos réseaux locaux et de vos équipements.", None),
            ("Microsoft 365", "Conseil, déploiement et accompagnement de vos outils collaboratifs.", None),
            ("Sauvegarde des données", "Protection de vos données et mise en place de solutions de sauvegarde fiables.", None),
            ("Support informatique", "Assistance et maintenance pour un quotidien sans interruption de service.", None),
        ],
        "steps": [
            ("Analyse", "Nous étudions vos besoins et votre environnement.", "fa-solid fa-magnifying-glass"),
            ("Proposition", "Nous vous proposons une solution adaptée.", "fa-solid fa-file-lines"),
            ("Déploiement", "Nous installons et configurons les équipements et services.", "fa-solid fa-gear"),
            ("Suivi", "Nous restons à vos côtés pour assurer le bon fonctionnement.", "fa-solid fa-chart-simple"),
        ],
        "faqs": [
            ("Comment se passe une migration vers Microsoft 365 ?", "Une migration préparée selon vos comptes et vos données."),
            ("Proposez-vous une assistance en cas de problème ?", "Un accompagnement défini selon vos besoins."),
        ],
    },
    {
        "slug": "logiciels-sites-web",
        "fields": {
            "tagline": "Donnez vie à vos projets digitaux",
            "hero_text": "Des solutions web et logiciels adaptées à votre activité.",
            "solutions_title": "Nos services |digitaux",
            "solutions_subtitle": "Des solutions sur mesure, de la conception à la mise en ligne.",
            "steps_title": "Notre |accompagnement",
            "steps_subtitle": "De l'idée à la mise en production.",
            "cta_title": "Parlons de votre projet",
            "cta_text": "Transformons vos idées en solutions digitales.",
        },
        "benefits": [],
        "subservices": [
            ("Sites vitrines", "Des sites modernes pour présenter votre activité.", "logiciels-ecran-batiment.jpg"),
            ("E-commerce", "Des boutiques en ligne performantes et sécurisées.", None),
            ("Applications métier", "Des solutions spécifiques à vos besoins.", "logiciels-tableaux-de-bord.jpg"),
            ("Maintenance web", "Suivi, mises à jour et évolutions continues.", None),
        ],
        "steps": [
            ("Échange", "", "fa-solid fa-comments"),
            ("Conception", "", "fa-solid fa-pen-ruler"),
            ("Développement", "", "fa-solid fa-code"),
            ("Mise en ligne", "", "fa-solid fa-rocket"),
        ],
        "faqs": [],
    },
]


class Command(BaseCommand):
    help = "Remplit les pages Microsoft 365 et Logiciels & sites web d'après les maquettes"

    def handle(self, *args, **options):
        for page in PAGES:
            service = Service.objects.filter(slug=page["slug"]).first()
            if not service:
                self.stdout.write(f"Service introuvable : {page['slug']} (lance seed_services puis seed_contenu)")
                continue
            for field, value in page["fields"].items():
                setattr(service, field, value)
            service.save()

            for rel in ("benefits", "subservices", "steps", "faqs"):
                getattr(service, rel).all().delete()

            for i, (title, desc, icon) in enumerate(page["benefits"]):
                Benefit.objects.create(service=service, title=title, description=desc, icon=icon, order=i)
            for i, (title, desc, img) in enumerate(page["subservices"]):
                SubService.objects.create(service=service, title=title, description=desc,
                                          image=copy_image(img, "subservices"), order=i)
            for i, (title, desc, icon) in enumerate(page["steps"]):
                ProcessStep.objects.create(service=service, title=title, description=desc, icon=icon, order=i)
            for i, (q, a) in enumerate(page["faqs"]):
                FAQ.objects.create(service=service, question=q, answer=a, order=i)
            self.stdout.write(f"OK : {service.title}")