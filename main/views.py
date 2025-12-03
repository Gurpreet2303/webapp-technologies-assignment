from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail

from .models import OrganisationInfo, Service, NewsItem
from .forms import ContactForm
from django.db import models


def get_organisation():
    """Helper: get the single OrganisationInfo record, or None."""
    return OrganisationInfo.objects.first()


def home(request):
    organisation = get_organisation()
    featured_services = Service.objects.filter(is_active=True)[:3]
    latest_news = NewsItem.objects.filter(is_published=True)[:3]

    context = {
        "page_title": "Home",
        "organisation": organisation,
        "featured_services": featured_services,
        "latest_news": latest_news,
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
    """List services, with optional search."""
    organisation = get_organisation()
    query = request.GET.get("q", "").strip()

    services_qs = Service.objects.filter(is_active=True)
    if query:
        services_qs = services_qs.filter(
            models.Q(title__icontains=query) | models.Q(short_description__icontains=query)
        )

    context = {
        "page_title": "Services",
        "organisation": organisation,
        "services": services_qs,
        "query": query,
    }
    return render(request, "services.html", context)


def service_detail(request, slug):
    """Detail page for a single service."""
    organisation = get_organisation()
    service = get_object_or_404(Service, slug=slug, is_active=True)
    related_news = service.news_items.filter(is_published=True)[:5]

    context = {
        "page_title": service.title,
        "organisation": organisation,
        "service": service,
        "related_news": related_news,
    }
    return render(request, "service_detail.html", context)


def news_list(request):
    organisation = get_organisation()
    news_items = NewsItem.objects.filter(is_published=True)

    context = {
        "page_title": "News",
        "organisation": organisation,
        "news_items": news_items,
    }
    return render(request, "news.html", context)


def news_detail(request, slug):
    organisation = get_organisation()
    news_item = get_object_or_404(NewsItem, slug=slug, is_published=True)

    context = {
        "page_title": news_item.title,
        "organisation": organisation,
        "news_item": news_item,
    }
    return render(request, "news_detail.html", context)


def contact(request):
    organisation = get_organisation()

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            message_obj = form.save()
            # send email to console backend
            subject = f"[Case Study Site] {message_obj.subject}"
            body = (
                f"From: {message_obj.name} <{message_obj.email}>\n\n"
                f"Message:\n{message_obj.message}"
            )
            send_mail(
                subject,
                body,
                None,  # uses DEFAULT_FROM_EMAIL
                [organisation.contact_email or "info@casestudy.org"],
            )
            messages.success(request, "Thank you for your message. We will be in touch.")
            return redirect("main:contact")
    else:
        form = ContactForm()

    context = {
        "page_title": "Contact",
        "organisation": organisation,
        "form": form,
    }
    return render(request, "contact.html", context)
