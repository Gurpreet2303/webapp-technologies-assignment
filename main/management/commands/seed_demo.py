from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta, date

from main.models import OrganisationInfo, Service, NewsItem


class Command(BaseCommand):
    help = "Populate the database with demo data for the case study site."

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING("Seeding demo data..."))

        # --- OrganisationInfo ---
        org, created = OrganisationInfo.objects.get_or_create(
            name="Case Study Organisation",
            defaults={
                "tagline": "Delivering integrated digital solutions for our community.",
                "description": (
                    "Case Study Organisation is a mid-sized service provider focused on "
                    "improving access to digital services for local residents. The "
                    "organisation collaborates with public, private, and voluntary "
                    "sector partners to deliver inclusive, user-centred solutions."
                ),
                "founded_year": 2012,
                "location": "Leeds, United Kingdom",
                "contact_email": "info@casestudy.org",
            },
        )

        if created:
            self.stdout.write(self.style.SUCCESS("Created OrganisationInfo record."))
        else:
            self.stdout.write(self.style.WARNING("OrganisationInfo already exists, using existing record."))

        # --- Services ---
        services_data = [
            {
                "title": "Digital Advice & Support Desk",
                "short_description": (
                    "Front-line helpdesk offering guidance on using digital services, "
                    "resolving login issues, and answering general queries."
                ),
                "icon_name": "support",
                "display_order": 1,
            },
            {
                "title": "Online Booking Platform",
                "short_description": (
                    "Self-service booking for appointments, workshops, and events. "
                    "Designed to reduce waiting times and improve convenience."
                ),
                "icon_name": "booking",
                "display_order": 2,
            },
            {
                "title": "Community Training Workshops",
                "short_description": (
                    "Regular training sessions to improve digital skills and confidence "
                    "among residents and staff members."
                ),
                "icon_name": "training",
                "display_order": 3,
            },
            {
                "title": "Feedback & Insight Portal",
                "short_description": (
                    "Online surveys and feedback tools that gather insight into how "
                    "services are used and where improvements can be made."
                ),
                "icon_name": "insights",
                "display_order": 4,
            },
            {
                "title": "Partner Collaboration Hub",
                "short_description": (
                    "A secure area where partner organisations can share documents, "
                    "track actions, and coordinate joint projects."
                ),
                "icon_name": "partners",
                "display_order": 5,
            },
            {
                "title": "Service Performance Dashboard",
                "short_description": (
                    "Internal dashboard summarising key metrics such as usage levels, "
                    "satisfaction scores, and response times."
                ),
                "icon_name": "analytics",
                "display_order": 6,
            },
        ]

        service_objects = []

        for data in services_data:
            service, created = Service.objects.get_or_create(
                title=data["title"],
                defaults={
                    "short_description": data["short_description"],
                    "is_active": True,
                    "display_order": data["display_order"],
                    "icon_name": data["icon_name"],
                },
            )
            service_objects.append(service)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created service: {service.title}"))
            else:
                self.stdout.write(self.style.WARNING(f"Service already exists: {service.title}"))

        # --- News items ---
        # Use today and previous days for dates
        today = date.today()

        news_data = [
            {
                "title": "New Online Booking Platform Launched",
                "summary": (
                    "The organisation has launched a new online booking platform for "
                    "appointments and events, reducing manual administration and "
                    "improving flexibility for users."
                ),
                "days_ago": 3,
                "service_index": 1,  # Online Booking Platform
            },
            {
                "title": "Community Training Schedule Announced",
                "summary": (
                    "A quarterly schedule of digital skills workshops has been "
                    "published, including beginner and intermediate sessions."
                ),
                "days_ago": 10,
                "service_index": 2,
            },
            {
                "title": "Feedback Portal Receives 500th Response",
                "summary": (
                    "The Feedback & Insight Portal has collected over 500 responses, "
                    "providing valuable insight into user experience."
                ),
                "days_ago": 20,
                "service_index": 3,
            },
            {
                "title": "Partnership Agreement Signed with Local Council",
                "summary": (
                    "A new collaboration agreement has been signed with the local "
                    "council to co-design digital services."
                ),
                "days_ago": 30,
                "service_index": 4,
            },
            {
                "title": "Service Dashboard Updated with Real-Time Metrics",
                "summary": (
                    "The internal dashboard now shows near real-time data, helping "
                    "managers respond quickly to emerging issues."
                ),
                "days_ago": 5,
                "service_index": 5,
            },
            {
                "title": "Drop-in Digital Advice Sessions Expanded",
                "summary": (
                    "Additional drop-in sessions have been scheduled following high "
                    "demand from residents needing one-to-one support."
                ),
                "days_ago": 14,
                "service_index": 0,
            },
            {
                "title": "User Satisfaction Scores Improve",
                "summary": (
                    "Latest survey results show a significant increase in overall "
                    "satisfaction, particularly for the online booking experience."
                ),
                "days_ago": 7,
                "service_index": 1,
            },
            {
                "title": "Accessibility Review Completed",
                "summary": (
                    "An external accessibility review has been completed, and a number "
                    "of improvements are being implemented across all services."
                ),
                "days_ago": 25,
                "service_index": None,  # not linked to a single service
            },
        ]

        for item in news_data:
            published = today - timedelta(days=item["days_ago"])
            related_service = None
            if item["service_index"] is not None and 0 <= item["service_index"] < len(service_objects):
                related_service = service_objects[item["service_index"]]

            news_item, created = NewsItem.objects.get_or_create(
                title=item["title"],
                published_date=published,
                defaults={
                    "summary": item["summary"],
                    "is_published": True,
                    "related_service": related_service,
                },
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"Created news item: {news_item.title}"))
            else:
                self.stdout.write(self.style.WARNING(f"News item already exists: {news_item.title}"))

        self.stdout.write(self.style.SUCCESS("Demo data seeding complete."))
