from django.db import models


class OrganisationInfo(models.Model):
    """Single record describing the case-study organisation."""
    name = models.CharField(max_length=200)
    tagline = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    founded_year = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        verbose_name = "Organisation information"
        verbose_name_plural = "Organisation information"

    def __str__(self):
        return self.name


class Service(models.Model):
    """Key services / activities offered by the organisation."""
    title = models.CharField(max_length=150)
    short_description = models.TextField()
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title
