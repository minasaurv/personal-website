from typing import ClassVar

from django.contrib import admin

from .models import Badge, PortfolioImage, PortfolioItem, TodoItem


class PortfolioImageInline(admin.TabularInline):
    model = PortfolioImage
    extra = 1
    fields = ("image", "alt_text", "display_order")


@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "featured",
        "status",
        "display_order",
        "date_completed",
        "updated_at",
    )
    list_filter = ("status", "featured", "category", "date_completed")
    search_fields = ("title", "short_description", "full_description", "technologies")
    prepopulated_fields: ClassVar = {"slug": ("title",)}
    list_editable = ("featured", "status", "display_order")
    ordering = ("display_order", "-date_completed", "title")
    inlines = (PortfolioImageInline,)
    fieldsets = (
        (
            "Project",
            {
                "fields": (
                    "title",
                    "slug",
                    "category",
                    "short_description",
                    "full_description",
                )
            },
        ),
        ("Media", {"fields": ("featured_image",)}),
        (
            "Links and technology",
            {"fields": ("project_url", "github_url", "technologies")},
        ),
        (
            "Publication",
            {
                "fields": (
                    "status",
                    "featured",
                    "display_order",
                    "date_completed",
                )
            },
        ),
    )


@admin.register(TodoItem)
class TodoItemAdmin(admin.ModelAdmin):
    list_display = (
        "text",
        "completed",
        "show_on_chalkboard",
        "display_order",
        "updated_at",
    )
    list_filter = ("completed", "show_on_chalkboard")
    search_fields = ("text",)
    list_editable = ("completed", "show_on_chalkboard", "display_order")
    ordering = ("display_order", "created_at")


@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "date_obtained",
        "expiration_date",
        "is_active",
        "display_order",
    )
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    list_editable = ("is_active", "display_order")
    ordering = ("display_order", "title")
