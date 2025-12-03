from django.db import models
from django.utils.text import slugify
from django.db import models

class OrganisationInfo(models.Model):
    """Single record describing the case-study organisation."""
    name = models.CharField(max_length=200)
    tagline = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    founded_year = models.PositiveIntegerField(null=True, blank=True)

    location = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField(blank=True)

    class Meta:
        verbose_name = "Organisation information"
        verbose_name_plural = "Organisation information"

    def __str__(self):
        return self.name


class Service(models.Model):
    """Key services / activities offered by the organisation."""
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)

    short_description = models.TextField()
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    icon_name = models.CharField(
        max_length=50,
        blank=True,
        help_text="Optional short label for an icon or category (e.g. 'support', 'events').",
    )

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Service.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                counter += 1
                slug = f"{base_slug}-{counter}"
            self.slug = slug
        super().save(*args, **kwargs)


class NewsItem(models.Model):
    """News or announcements related to the organisation or its services."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)

    summary = models.TextField()
    published_date = models.DateField()
    is_published = models.BooleanField(default=True)

    related_service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="news_items",
    )

    class Meta:
        ordering = ["-published_date", "-id"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while NewsItem.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                counter += 1
                slug = f"{base_slug}-{counter}"
            self.slug = slug
        super().save(*args, **kwargs)


class ContactMessage(models.Model):
    """Messages submitted via the public contact form."""
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} ({self.email})"
