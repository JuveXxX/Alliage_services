from django.shortcuts import render

from apps.company.models import AboutItem
from apps.services.models import Service


def home(request):
    base = Service.objects.filter(is_active=True, show_on_home=True)
    return render(request, "public/home.html", {
        "services": base[:8],
        "hero_services": base.exclude(hero_image="")[:3],
    })


def about(request):
    groups = {}
    for item in AboutItem.objects.all():
        groups.setdefault(item.kind, []).append(item)
    return render(request, "public/about.html", {
        "domains": groups.get("domain", []),
        "why": groups.get("why", []),
        "clients": groups.get("client", []),
        "values": groups.get("value", []),
    })


def packs(request):
    services = (Service.objects.filter(is_active=True)
                .prefetch_related("subservices", "checklist"))
    return render(request, "public/packs.html", {"services": services})
