from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import PortfolioItem


class StaticSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return ["home", "projects"]

    def location(self, item):
        return reverse(item)


class PortfolioSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return PortfolioItem.objects.filter(status=PortfolioItem.Status.PUBLISHED)
