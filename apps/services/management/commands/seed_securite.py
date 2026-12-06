from django.core.management.base import BaseCommand
from apps.services.models import Service, Benefit, SubService, ProcessStep, Environment, FAQ


class Command(BaseCommand):
    help = "Remplit la page Sécurité électronique d'après la maquette"

    def handle(self, *args, **options):
        s = Service.objects.get(slug="securite-electronique")
        if s.benefits.exists():
            self.stdout.write("Déjà rempli, rien à faire.")
            return
        s.tagline = "Protégez vos locaux et gardez le contrôle."
        s.hero_text = "Vidéosurveillance, contrôle d'accès et alarmes : des solutions adaptées à votre activité."
        s.benefits_title = "Une réponse à vos enjeux |de sécurité"
        s.solutions_title = "Nos solutions |de sécurité"
        s.cta_title = "Parlons de votre projet de sécurité"
        s.cta_text = "Décrivez votre besoin pour obtenir une proposition adaptée."
        s.save()

        for i, (t, d, ic) in enumerate([
            ("Prévenir les intrusions", "Dissuadez les actes malveillants et protégez vos installations.", "fa-solid fa-shield-halved"),
            ("Maîtriser les accès", "Contrôlez qui entre et qui sort, selon vos règles.", "fa-solid fa-user-group"),
            ("Consulter vos images à distance", "Gardez un œil sur vos sites, où que vous soyez.", "fa-solid fa-display"),
        ]):
            Benefit.objects.create(service=s, title=t, description=d, icon=ic, order=i)

        for i, (t, d) in enumerate([
            ("Vidéosurveillance", "Caméras IP, vision nocturne et enregistrement. Accès à distance selon configuration."),
            ("Contrôle d'accès", "Badges et portes sécurisées. Autorisations adaptées à chaque utilisateur."),
            ("Alarmes anti-intrusion", "Détection de mouvement et d'ouverture. Alertes selon les équipements choisis."),
            ("Gestion de présence", "Suivi des horaires et rapports de présence. Une solution adaptée à vos équipes."),
        ]):
            SubService.objects.create(service=s, title=t, description=d, order=i)

        for i, (t, d, ic) in enumerate([
            ("Échange", "Nous écoutons votre besoin.", "fa-solid fa-comments"),
            ("Visite technique", "Analyse de votre site et de vos contraintes.", "fa-solid fa-magnifying-glass"),
            ("Proposition", "Une solution adaptée et un devis clair.", "fa-solid fa-file-lines"),
            ("Installation", "Mise en place par nos équipes.", "fa-solid fa-gear"),
            ("Formation", "Prise en main de vos équipements.", "fa-solid fa-users"),
            ("Maintenance", "Un suivi pour garantir la performance.", "fa-solid fa-screwdriver-wrench"),
        ]):
            ProcessStep.objects.create(service=s, title=t, description=d, icon=ic, order=i)

        for i, (t, d) in enumerate([
            ("Entreprises & bureaux", "Sécurisez vos locaux et vos collaborateurs."),
            ("Commerces & entrepôts", "Protégez vos stocks et vos espaces sensibles."),
            ("Résidences", "Plus de tranquillité au quotidien."),
        ]):
            Environment.objects.create(service=s, title=t, description=d, order=i)

        FAQ.objects.create(service=s, order=0, question="Puis-je consulter les caméras sur mon téléphone ?",
                           answer="Oui, avec un équipement compatible et une connexion adaptée.")
        FAQ.objects.create(service=s, order=1, question="Quel budget prévoir ?",
                           answer="Le devis dépend du site, des équipements et de vos besoins.")
        self.stdout.write(self.style.SUCCESS("Page Sécurité remplie"))