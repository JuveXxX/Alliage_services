from django.db import models
from apps.services.models import Service


class QuoteRequest(models.Model):
    class Delay(models.TextChoices):
        URGENT = "urgent", "Urgent"
        MONTH = "1m", "Moins d'1 mois"
        QUARTER = "3m", "1 à 3 mois"
        LONG = "3m+", "Plus de 3 mois"
        TBD = "tbd", "À discuter"

    class Status(models.TextChoices):
        NEW = "new", "Nouvelle"
        IN_PROGRESS = "progress", "En cours"
        DONE = "done", "Traitée"

    company = models.CharField("Entreprise", max_length=150)
    contact_name = models.CharField("Responsable", max_length=120)
    phone = models.CharField("Téléphone", max_length=30)
    email = models.EmailField("E-mail")
    address = models.CharField("Adresse", max_length=200, blank=True)
    work_location = models.CharField("Lieu d'exécution", max_length=200, blank=True)
    services = models.ManyToManyField(Service, verbose_name="Services souhaités")
    description = models.TextField("Description du besoin")
    delay = models.CharField(max_length=10, choices=Delay.choices,
                             default=Delay.TBD)
    budget = models.PositiveIntegerField("Budget (FCFA)", null=True, blank=True)
    notes = models.TextField("Observations", blank=True)
    status = models.CharField(max_length=10, choices=Status.choices,
                              default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Demande de devis"
        verbose_name_plural = "Demandes de devis"

    def __str__(self):
        return f"{self.company} ({self.created_at:%d/%m/%Y})"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)