import re

from django import forms

from apps.services.models import Service
from .models import ContactMessage, QuoteRequest

INPUT = ("w-full rounded-md border border-slate-300 bg-white px-3 py-2 text-sm "
         "focus:border-violet focus:outline-none focus:ring-2 focus:ring-violet/30")


class QuoteRequestForm(forms.ModelForm):
    # Champ piège anti-spam : invisible pour un humain, rempli par les robots
    website = forms.CharField(required=False, widget=forms.TextInput(
        attrs={"tabindex": "-1", "autocomplete": "off"}))

    delay = forms.ChoiceField(
        label="Délai souhaité",
        choices=[("", "Sélectionnez un délai")] + QuoteRequest.Delay.choices,
        error_messages={"required": "Indiquez un délai souhaité."},
    )
    services = forms.ModelMultipleChoiceField(
        label="Services souhaités",
        queryset=Service.objects.none(),
        widget=forms.CheckboxSelectMultiple,
        error_messages={"required": "Choisissez au moins un service."},
    )

    class Meta:
        model = QuoteRequest
        fields = ["company", "contact_name", "phone", "email", "address",
                  "work_location", "services", "description", "delay",
                  "budget", "notes"]
        widgets = {
            "description": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Précisez vos besoins, les quantités et les contraintes du projet…"}),
            "notes": forms.Textarea(attrs={"rows": 2}),
            "budget": forms.NumberInput(attrs={"min": 0}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["services"].queryset = Service.objects.filter(is_active=True)
        for name, field in self.fields.items():
            if name not in ("services", "website"):
                field.widget.attrs["class"] = INPUT
        self.fields["services"].widget.attrs["class"] = "h-4 w-4 accent-accent"

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        digits = re.sub(r"\D", "", phone)
        if not re.fullmatch(r"[0-9+\s().-]+", phone) or not 8 <= len(digits) <= 15:
            raise forms.ValidationError("Entrez un numéro de téléphone valide.")
        return phone


class ContactMessageForm(forms.ModelForm):
    # Champ piège anti-spam
    website = forms.CharField(required=False, widget=forms.TextInput(
        attrs={"tabindex": "-1", "autocomplete": "off"}))

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        labels = {"name": "Nom complet", "email": "E-mail",
                  "subject": "Objet", "message": "Message"}
        widgets = {"message": forms.Textarea(attrs={"rows": 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "website":
                field.widget.attrs["class"] = INPUT
