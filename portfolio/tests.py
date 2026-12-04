from datetime import date

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Badge, PortfolioItem, TodoItem


class PortfolioTests(TestCase):
    def setUp(self):
        self.published = PortfolioItem.objects.create(
            title="Published Project",
            slug="published-project",
            short_description="A published project.",
            featured_image="portfolio/test.png",
            technologies="Django, Python",
            status=PortfolioItem.Status.PUBLISHED,
            featured=True,
            display_order=1,
        )
        PortfolioItem.objects.create(
            title="Draft Project",
            slug="draft-project",
            short_description="A draft project.",
            featured_image="portfolio/test-draft.png",
            technologies="Django",
            status=PortfolioItem.Status.DRAFT,
            display_order=2,
        )

    def test_home_and_projects_render_published_items_only(self):
        home = self.client.get(reverse("home"))
        projects = self.client.get(reverse("projects"))

        self.assertContains(home, "Published Project")
        self.assertNotContains(home, "Draft Project")
        self.assertContains(projects, "Published Project")
        self.assertNotContains(projects, "Draft Project")

    def test_error_page_keeps_semantic_navigation_and_main(self):
        missing = self.client.get("/a-page-that-does-not-exist/")

        self.assertEqual(missing.status_code, 404)
        self.assertContains(missing, 'id="main-content"', status_code=404)

    def test_public_project_page_has_accessible_image_text(self):
        response = self.client.get(reverse("projects"))
        self.assertContains(response, 'alt="Published Project thumbnail"')

    def test_healthcheck_returns_ok(self):
        response = self.client.get(reverse("healthcheck"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_base_template_renders_fontawesome_icons(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, 'class="fa-brands fa-github"')

    def test_chalkboard_items_render_on_homepage(self):
        TodoItem.objects.create(
            text="Finish portfolio migration",
            show_on_chalkboard=True,
            display_order=1,
        )
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Notes")
        self.assertContains(response, "Finish portfolio migration")

    def test_badges_render_in_display_order_and_hide_inactive_items(self):
        Badge.objects.create(
            title="Later Badge",
            image_url="https://example.com/later.png",
            image_alt_text="Later badge",
            display_order=2,
        )
        Badge.objects.create(
            title="Earlier Badge",
            image_url="https://example.com/earlier.png",
            image_alt_text="Earlier badge",
            display_order=1,
            date_obtained=date(2025, 2, 3),
            expiration_date=date(2026, 2, 3),
        )
        Badge.objects.create(
            title="Hidden Badge",
            image_url="https://example.com/hidden.png",
            image_alt_text="Hidden badge",
            is_active=False,
            display_order=2,
        )

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Earlier Badge")
        self.assertContains(response, "Obtained:")
        self.assertContains(response, "February 3, 2025")
        self.assertContains(response, "Expires:")
        self.assertContains(response, "February 3, 2026")
        self.assertContains(response, "Later Badge")
        self.assertNotContains(response, "Hidden Badge")
        self.assertLess(
            response.content.index(b"Earlier Badge"),
            response.content.index(b"Later Badge"),
        )

    def test_badges_can_be_added_in_admin(self):
        user = get_user_model().objects.create_superuser(
            username="badge-admin",
            email="badge-admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse("admin:portfolio_badge_add"),
            {
                "title": "Admin Badge",
                "image_url": "https://example.com/admin.png",
                "image_alt_text": "Admin badge",
                "badge_url": "https://example.com/badges/admin",
                "description": "An admin-managed badge.",
                "date_obtained": "2024-01-15",
                "expiration_date": "2025-01-15",
                "display_order": "3",
                "is_active": "on",
            },
        )

        self.assertEqual(response.status_code, 302)
        badge = Badge.objects.get(title="Admin Badge")
        self.assertEqual(badge.date_obtained, date(2024, 1, 15))
        self.assertEqual(badge.expiration_date, date(2025, 1, 15))

    def test_badge_requires_an_image_or_public_image_url(self):
        badge = Badge(
            title="Missing Image",
            image_alt_text="Badge without an image",
        )

        with self.assertRaises(ValidationError):
            badge.full_clean()

    def test_admin_dashboard_renders_chalkboard(self):
        TodoItem.objects.create(
            text="Review accessibility notes",
            show_on_chalkboard=True,
            display_order=1,
        )
        user = get_user_model().objects.create_superuser(
            username="admin-test",
            email="admin@example.com",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("admin:index"))

        self.assertContains(response, "TODO Chalkboard")
        self.assertContains(response, "Review accessibility notes")
