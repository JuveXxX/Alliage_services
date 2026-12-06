import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.urls import NoReverseMatch, reverse

from apps.services.models import Service
from .forms import ContactMessageForm, QuoteRequestForm

logger = logging.getLogger(__name__)


def _admin_url(request, name, pk):
    """Lien vers la fiche dans l'administration (vide si le modèle n'y est pas enregistré)."""
    try:
        return request.build_absolute_uri(reverse(name, args=[pk]))
    except NoReverseMatch:
        return "(non disponible)"


def _send(subject, body, reply_to):
    """Envoie un e-mail aux destinataires du site, sans jamais faire échouer la requête."""
    if not settings.QUOTE_RECIPIENTS:
        return
    try:
        EmailMessage(subject=subject, body=body,
                     to=settings.QUOTE_RECIPIENTS, reply_to=[reply_to]).send()
    except Exception:
        # La demande est déjà enregistrée : une panne d'e-mail ne doit pas la perdre
        logger.exception("Échec de l'envoi de l'e-mail : %s", subject)


def _notify_quote(request, quote):
    services = ", ".join(s.title for s in quote.services.all())
    admin_url = _admin_url(request, "admin:contact_quoterequest_change", quote.pk)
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
    _send(f"Nouvelle demande de devis : {quote.company}", body, quote.email)


def _notify_message(request, msg):
    admin_url = _admin_url(request, "admin:contact_contactmessage_change", msg.pk)
    body = (
        f"Nouveau message depuis le site\n\n"
        f"Nom : {msg.name}\n"
        f"E-mail : {msg.email}\n"
        f"Objet : {msg.subject or '-'}\n\n"
        f"{msg.message}\n\n"
        f"Voir dans l'administration : {admin_url}\n"
    )
    _send(f"Nouveau message : {msg.subject or msg.name}", body, msg.email)


def quote_request(request):
    if request.method == "POST":
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            if form.cleaned_data.get("website"):  # robot : on fait semblant
                request.session["quote_ok"] = True
                return redirect("contact:quote_thanks")
            quote = form.save()
            _notify_quote(request, quote)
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


def contact(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            if not form.cleaned_data.get("website"):  # sinon : robot, on ignore
                _notify_message(request, form.save())
            messages.success(
                request, "Merci, votre message a bien été envoyé. Nous vous répondrons rapidement.")
            return redirect("contact:contact")
    else:
        form = ContactMessageForm()
    return render(request, "public/contact/contact.html", {"form": form})
