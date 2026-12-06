from django.db import models


class Service(models.Model):
    title = models.CharField("Titre", max_length=120)
    slug = models.SlugField(unique=True)
    tagline = models.CharField("Accroche", max_length=160, blank=True)
    summary = models.TextField("Résumé", blank=True)
    icon = models.CharField("Icône", max_length=50, blank=True)
    hero_image = models.ImageField(upload_to="services/", blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    show_on_home = models.BooleanField("Afficher sur l'accueil", default=True)
    hero_text = models.TextField("Texte du bandeau", blank=True)
    benefits_title = models.CharField("Titre des enjeux (| avant la partie orange)", max_length=120, blank=True)
    solutions_title = models.CharField("Titre des prestations (| avant la partie orange)", max_length=120, blank=True)
    cta_title = models.CharField("Titre du bandeau final", max_length=120, blank=True)
    cta_text = models.CharField("Texte du bandeau final", max_length=200, blank=True)
    presentation = models.TextField("Présentation", blank=True)
    checklist_title = models.CharField("Titre de la liste", max_length=80,
                                       blank=True, default="Services inclus")
    benefits_subtitle = models.CharField("Sous-titre des enjeux", max_length=200, blank=True)
    solutions_subtitle = models.CharField("Sous-titre des prestations", max_length=200, blank=True)
    steps_title = models.CharField("Titre des étapes (| avant la partie orange)", max_length=120, blank=True)
    steps_subtitle = models.CharField("Sous-titre des étapes", max_length=200, blank=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


    @staticmethod
    def _split(text):
        head, _, tail = text.partition("|")
        return head.strip(), tail.strip()

    @property
    def benefits_parts(self):
        return self._split(self.benefits_title)

    @property
    def solutions_parts(self):
        return self._split(self.solutions_title)

    @property
    def steps_parts(self):
        return self._split(self.steps_title)


class SubService(models.Model):
    service = models.ForeignKey(Service, related_name="subservices",
                                on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="subservices/", blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]


class ProcessStep(models.Model):
    service = models.ForeignKey(Service, related_name="steps",
                                on_delete=models.CASCADE)
    title = models.CharField(max_length=80)
    description = models.CharField(max_length=200, blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    icon = models.CharField(max_length=50, blank=True, default="fa-solid fa-circle-check")


    class Meta:
        ordering = ["order"]


class FAQ(models.Model):
    service = models.ForeignKey(Service, related_name="faqs", null=True,
                                blank=True, on_delete=models.CASCADE)
    question = models.CharField(max_length=200)
    answer = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)


class Pack(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    features = models.TextField("Contenu (une ligne par point)", blank=True)
    services = models.ManyToManyField(Service, blank=True)
    order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)


class Benefit(models.Model):
    service = models.ForeignKey(Service, related_name="benefits",
                                on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=200, blank=True)
    icon = models.CharField(max_length=50, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]


class Environment(models.Model):
    service = models.ForeignKey(Service, related_name="environments",
                                on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to="environments/", blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]


class ChecklistItem(models.Model):
    service = models.ForeignKey(Service, related_name="checklist",
                                on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]