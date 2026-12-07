from django.db import models
from solo.models import SingletonModel


# SingletonModel ensures there is one settings object instead of many
class SiteSettings(SingletonModel):
    whatsapp = models.CharField(max_length=30, blank=True)
    linkedin = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    logo = models.ImageField(upload_to="branding/", blank=True)
    footer_text = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = "Site settings"
        verbose_name_plural = "Site settings"

    def __str__(self):
        return "Site settings"


class Section(models.Model):
    SECTION_KEYS = [
        ("hero", "Hero"),
        ("about", "About"),
        ("vision", "Vision"),
        ("mission", "Mission"),
    ]

    key = models.SlugField(
        unique=True,
        choices=SECTION_KEYS,
    )

    title = models.CharField(max_length=200)
    body = models.TextField(blank=True)
    image = models.ImageField(
        upload_to="sections/",
        blank=True,
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["key"]

    def __str__(self):
        return self.title or self.key
