from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class PortfolioItem(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    short_description = models.TextField(max_length=500)
    full_description = models.TextField(blank=True)
    featured_image = models.ImageField(upload_to="portfolio/")
    project_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    technologies = models.CharField(
        max_length=500,
        help_text="Comma-separated technologies, for example: Django, PostgreSQL, Redis",
    )
    category = models.CharField(max_length=100, default="Web Development")
    date_completed = models.DateField(blank=True, null=True)
    featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=100)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("display_order", "-date_completed", "title")
        verbose_name = "portfolio item"
        verbose_name_plural = "portfolio items"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("projects")

    @property
    def technology_list(self):
        return [item.strip() for item in self.technologies.split(",") if item.strip()]


class PortfolioImage(models.Model):
    item = models.ForeignKey(
        PortfolioItem,
        related_name="additional_images",
        on_delete=models.CASCADE,
    )
    image = models.ImageField(upload_to="portfolio/gallery/")
    alt_text = models.CharField(max_length=200)
    display_order = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ("display_order", "id")

    def __str__(self):
        return f"{self.item.title} image"


class TodoItem(models.Model):
    text = models.CharField(max_length=180)
    completed = models.BooleanField(default=False)
    show_on_chalkboard = models.BooleanField(
        default=True,
        help_text="Show this item on the homepage chalkboard.",
    )
    display_order = models.PositiveIntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("display_order", "created_at")
        verbose_name = "TODO item"
        verbose_name_plural = "TODO items"

    def __str__(self):
        return self.text


class Badge(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(
        upload_to="badges/",
        blank=True,
        help_text="Upload a badge image or use the public image URL below.",
    )
    image_url = models.URLField(
        blank=True,
        help_text="Optional public image URL if you are not uploading an image.",
    )
    image_alt_text = models.CharField(max_length=200)
    badge_url = models.URLField(blank=True, help_text="Link to the badge details.")
    description = models.TextField(blank=True)
    date_obtained = models.DateField(blank=True, null=True)
    expiration_date = models.DateField(blank=True, null=True)
    display_order = models.PositiveIntegerField(default=100)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("display_order", "title")
        verbose_name = "badge"
        verbose_name_plural = "badges"

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        if not self.image and not self.image_url:
            raise ValidationError(
                {"image_url": "Upload a badge image or provide a public image URL."}
            )
