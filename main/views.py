from django.shortcuts import render
from .models import OrganisationInfo, Service


def get_organisation():
    """Helper: get the single OrganisationInfo record, or None."""
    return OrganisationInfo.objects.first()


def home(request):
    organisation = get_organisation()
    featured_services = Service.objects.filter(is_active=True)[:3]

    context = {
        "page_title": "Home",
        "organisation": organisation,
        "featured_services": featured_services,
    }
    return render(request, "home.html", context)


def about(request):
    organisation = get_organisation()

    context = {
        "page_title": "About",
        "organisation": organisation,
    }
    return render(request, "about.html", context)


def services(request):
    organisation = get_organisation()
    services = Service.objects.filter(is_active=True)

    context = {
        "page_title": "Services",
        "organisation": organisation,
        "services": services,
    }
    return render(request, "services.html", context)
