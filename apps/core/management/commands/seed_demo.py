from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError

STEPS = ["seed_services", "seed_securite", "seed_contenu",
         "seed_pages", "seed_images", "seed_about"]


class Command(BaseCommand):
    help = "Prépare une base de démonstration complète (lance les seed_* dans l'ordre)"

    def handle(self, *args, **options):
        for name in STEPS:
            try:
                call_command(name)
            except CommandError as exc:
                self.stdout.write(self.style.WARNING(f"Ignoré : {name} ({exc})"))
