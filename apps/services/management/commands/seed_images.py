import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.services.models import Service

SRC = Path(settings.BASE_DIR) / "seed_images"

HEROES = {
    "informatique-microsoft-365": "informatique-reseaux.jpg",
    "logiciels-sites-web": "logiciels-developpeur.jpg",
    "electricite-energie-solaire": "solaire-panneaux.jpg",
    "maintenance-ingenierie": "maintenance-pompe.jpg",
    "plomberie-climatisation": "climatisation-technicien.jpg",
    "batiment-travaux-publics": "btp-chantier-grues.jpg",
    "mise-a-disposition-personnel": "personnel-entretien.jpg",
}


class Command(BaseCommand):
    help = "Associe les images de seed_images/ aux bandeaux des services"

    def handle(self, *args, **options):
        dest = Path(settings.MEDIA_ROOT) / "services"
        dest.mkdir(parents=True, exist_ok=True)
        for slug, filename in HEROES.items():
            src = SRC / filename
            service = Service.objects.filter(slug=slug).first()
            if not service or not src.exists():
                self.stdout.write(f"Ignoré : {slug}")
                continue
            shutil.copy(src, dest / filename)
            service.hero_image.name = f"services/{filename}"
            service.save(update_fields=["hero_image"])
            self.stdout.write(f"OK : {slug}")