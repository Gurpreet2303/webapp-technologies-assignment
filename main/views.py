from django.shortcuts import render

def home(request):
    context = {
        "page_title": "Home",
    }
    return render(request, "home.html", context)


def about(request):
    context = {
        "page_title": "About",
    }
    return render(request, "about.html", context)


def services(request):
    context = {
        "page_title": "Services",
    }
    return render(request, "services.html", context)
