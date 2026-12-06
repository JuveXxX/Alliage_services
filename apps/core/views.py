from django.shortcuts import render
from apps.services.models import Service


def home(request):
    services = Service.objects.filter(is_active=True, show_on_home=True)[:8]
    hero_services = (Service.objects.filter(is_active=True, show_on_home=True)
                     .exclude(hero_image="")[:3])
    return render(request, "public/home.html",
                  {"services": services, "hero_services": hero_services})