from django.db import models


class InquiryStatus(models.TextChoices):
    NEW = "new", "New"
    CONTACTED = "contacted", "Contacted"
    DONE = "done", "Done"


class ContactMessage(models.Model):
    name = models.CharField(
        max_length=150,
    )

    email = models.EmailField()

    phone = models.CharField(
        max_length=40,
        blank=True,
    )

    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=InquiryStatus.choices,
        default=InquiryStatus.NEW,
    )

    internal_notes = models.TextField(
        blank=True,
        help_text="Private notes. These are not shown on the public website.",
    )
    # The honeypot field is an anti-spam field. Normal users leave it empty. Bots often fill every field, allowing us to reject those submissions later
    honeypot = models.CharField(
        max_length=100,
        blank=True,
        editable=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact message"
        verbose_name_plural = "Contact messages"

    def __str__(self):
        return f"{self.name} - {self.email}"


class Registration(models.Model):
    program = models.ForeignKey(
        "programs.Program",
        on_delete=models.PROTECT,
        related_name="registrations",
    )

    name = models.CharField(
        max_length=150,
    )

    email = models.EmailField()

    phone = models.CharField(
        max_length=40,
    )

    notes = models.TextField(
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=InquiryStatus.choices,
        default=InquiryStatus.NEW,
    )

    internal_notes = models.TextField(
        blank=True,
        help_text="Private notes for the admin team.",
    )

    honeypot = models.CharField(
        max_length=100,
        blank=True,
        editable=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Registration"
        verbose_name_plural = "Registrations"

    def __str__(self):
        return f"{self.name} - {self.program}"
