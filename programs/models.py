from django.db import models


class TrainingField(models.Model):
    title = models.CharField(
        max_length=200,
        help_text="Name of the training field",
    )

    slug = models.SlugField(
        unique=True,
        help_text="URL-friendly name, for example renewable-energy",
    )

    summary = models.TextField(
        help_text="Short description of this training field",
    )

    image = models.ImageField(
        upload_to="fields/",
        blank=True,
        help_text="Recommended image format: JPG, PNG, or WebP",
    )

    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order. Use 1, 2, 3...",
    )

    is_published = models.BooleanField(
        default=True,
        help_text="Only published fields appear on the public website",
    )

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Training field"
        verbose_name_plural = "Training fields"

    def __str__(self):
        return self.title


class Program(models.Model):
    MODE_CHOICES = [
        ("online", "Online"),
        ("in_person", "In person"),
        ("hybrid", "Hybrid"),
    ]
    # on_delete=models.PROTECT prevents someone from deleting a training field while programs still use it
    field = models.ForeignKey(
        TrainingField,
        on_delete=models.PROTECT,
        related_name="programs",
        help_text="Training field associated with this program",
    )

    title = models.CharField(
        max_length=200,
        help_text="Program name",
    )

    description = models.TextField(
        help_text="Full program description",
    )

    trainer = models.CharField(
        max_length=200,
        blank=True,
        help_text="Trainer or instructor name",
    )

    start_date = models.DateField(
        null=True,
        blank=True,
        help_text="Starting date of the program",
    )

    duration = models.CharField(
        max_length=100,
        blank=True,
        help_text="For example: 3 days or 6 weeks",
    )

    mode = models.CharField(
        max_length=20,
        choices=MODE_CHOICES,
        default="online",
        help_text="How the program will be delivered",
    )

    location = models.CharField(
        max_length=200,
        blank=True,
        help_text="Location for in-person programs",
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Leave empty if the program is free or price is not decided",
    )

    image = models.ImageField(
        upload_to="programs/",
        blank=True,
        help_text="Recommended image format: JPG, PNG, or WebP",
    )

    registration_open = models.BooleanField(
        default=True,
        help_text="Allow visitors to register for this program",
    )

    is_published = models.BooleanField(
        default=False,
        help_text="Draft programs are hidden from the public API",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["-start_date", "-created_at"]
        verbose_name = "Program"
        verbose_name_plural = "Programs"

    def __str__(self):
        return self.title
