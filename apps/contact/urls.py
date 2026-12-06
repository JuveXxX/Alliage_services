from django.urls import path
from . import views

app_name = "contact"

urlpatterns = [
    path("devis/", views.quote_request, name="quote"),
    path("devis/merci/", views.quote_thanks, name="quote_thanks"),
]