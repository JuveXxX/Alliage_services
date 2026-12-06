import logging

from django.conf import settings
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.urls import reverse

from apps.services.models import Service
from .forms import QuoteRequestForm

logger = logging.getLogger(__name__)


def _notify(request, quote):
    if not settings.QUOTE_RECIPIENTS:
        return
    services = ", ".join(s.title for s in quote.services.all())
    admin_url = request.build_absolute_uri(
        reverse("admin:contact_quoterequest_change", args=[quote.pk]))
    body = (
        f"Nouvelle demande de devis\n\n"
        f"Entreprise : {quote.company}\n"
        f"Responsable : {quote.contact_name}\n"
        f"Téléphone : {quote.phone}\n"
        f"E-mail : {quote.email}\n"
        f"Adresse : {quote.address or '-'}\n"
        f"Lieu d'exécution : {quote.work_location or '-'}\n\n"
        f"Services : {services}\n"
        f"Délai : {quote.get_delay_display()}\n"
        f"Budget estimatif : {quote.budget or 'non précisé'} FCFA\n\n"
        f"Description :\n{quote.description}\n\n"
        f"Observations : {quote.notes or '-'}\n\n"
        f"Voir dans l'administration : {admin_url}\n"
    )
    try:
        EmailMessage(
            subject=f"Nouvelle demande de devis : {quote.company}",
            body=body, to=settings.QUOTE_RECIPIENTS, reply_to=[quote.email],
        ).send()
    except Exception:
        # La demande est déjà enregistrée : une panne d'e-mail ne doit pas la perdre
        logger.exception("Échec de l'envoi de l'e-mail pour le devis %s", quote.pk)


def quote_request(request):
    if request.method == "POST":
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            if form.cleaned_data.get("website"):  # robot : on fait semblant
                request.session["quote_ok"] = True
                return redirect("contact:quote_thanks")
            quote = form.save()
            _notify(request, quote)
            request.session["quote_ok"] = True
            return redirect("contact:quote_thanks")
    else:
        initial = {}
        slug = request.GET.get("service")
        if slug:
            service = Service.objects.filter(slug=slug, is_active=True).first()
            if service:
                initial["services"] = [service.pk]
        form = QuoteRequestForm(initial=initial)
    return render(request, "public/contact/quote.html", {"form": form})


def quote_thanks(request):
    if not request.session.pop("quote_ok", False):
        return redirect("contact:quote")
    return render(request, "public/contact/quote_thanks.html")