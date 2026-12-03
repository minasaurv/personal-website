from django.db import migrations

OLD_URL = "https://tech2gether.com"
NEW_URL = "https://www.tech2gether.net/"


def update_url(apps, schema_editor):
    PortfolioItem = apps.get_model("portfolio", "PortfolioItem")
    PortfolioItem.objects.filter(slug="tech2gether", project_url=OLD_URL).update(
        project_url=NEW_URL
    )


def revert_url(apps, schema_editor):
    PortfolioItem = apps.get_model("portfolio", "PortfolioItem")
    PortfolioItem.objects.filter(slug="tech2gether", project_url=NEW_URL).update(
        project_url=OLD_URL
    )


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0004_alter_portfolioimage_id_alter_portfolioitem_id"),
    ]

    operations = [
        migrations.RunPython(update_url, revert_url),
    ]
