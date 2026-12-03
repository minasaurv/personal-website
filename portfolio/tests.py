from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import PortfolioItem, TodoItem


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
