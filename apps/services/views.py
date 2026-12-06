
from django.shortcuts import get_object_or_404, render
from .models import Service


def service_list(request):
    services = Service.objects.filter(is_active=True)
    return render(request, "public/services/list.html", {"services": services})


def service_detail(request, slug):
    qs = Service.objects.filter(is_active=True).prefetch_related(
        "benefits", "subservices", "steps", "environments", "faqs", "checklist")
    service = get_object_or_404(qs, slug=slug)
    return render(request, "public/services/detail.html", {"service": service})