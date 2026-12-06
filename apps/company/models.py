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

    class Meta:
        verbose_name = "Paramètres du site"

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