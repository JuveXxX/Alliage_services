from django.db import models


class SiteSettings(models.Model):
    phone_1 = models.CharField("Téléphone 1", max_length=20, default="068407820")
    phone_2 = models.CharField("Téléphone 2", max_length=20, blank=True,
                               default="044707111")
    whatsapp = models.CharField("WhatsApp", max_length=20, default="068407820")
    email = models.EmailField(blank=True)
    facebook = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    address = models.CharField(max_length=200,
                               default="Pointe-Noire, République du Congo")

    about_text = models.TextField(
        "À propos : présentation", blank=True,
        help_text="Séparez les paragraphes par une ligne vide.")
    mission = models.TextField("À propos : mission", blank=True)
    vision = models.TextField("À propos : vision", blank=True)

    class Meta:
        verbose_name = "Paramètres du site"
        verbose_name_plural = "Paramètres du site"

    def __str__(self):
        return "Paramètres du site"

    def save(self, *args, **kwargs):
        self.pk = 1  # une seule ligne possible
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def whatsapp_url(self):
        return f"https://wa.me/242{self.whatsapp}"


class AboutItem(models.Model):
    class Kind(models.TextChoices):
        DOMAIN = "domain", "Domaine d'expertise"
        WHY = "why", "Pourquoi nous choisir"
        CLIENT = "client", "Client cible"
        VALUE = "value", "Valeur"

    kind = models.CharField("Rubrique", max_length=10, choices=Kind.choices)
    title = models.CharField("Titre", max_length=150)
    icon = models.CharField("Icône Font Awesome", max_length=50, blank=True)
    order = models.PositiveSmallIntegerField("Ordre", default=0)

    class Meta:
        ordering = ["kind", "order"]
        verbose_name = "Élément de la page À propos"
        verbose_name_plural = "Éléments de la page À propos"

    def __str__(self):
        return self.title
