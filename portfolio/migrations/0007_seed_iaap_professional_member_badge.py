from django.db import migrations


BADGE_TITLE = "IAAP Professional Member"
BADGE_URL = (
    "https://www.credly.com/badges/"
    "f0a2d42f-444d-4aed-b854-45e383dff7f4/linked_in?t=tpjbpk"
)


def add_iaap_badge(apps, schema_editor):
    Badge = apps.get_model("portfolio", "Badge")
    Badge.objects.get_or_create(
        title=BADGE_TITLE,
        defaults={
            "image_url": (
                "https://images.credly.com/images/"
                "18ec1f34-c540-4da3-b2c2-10112f917b12/linkedin_thumb_blob"
            ),
            "image_alt_text": "IAAP Professional Member badge",
            "badge_url": BADGE_URL,
            "description": (
                "Professional annual membership supporting accessibility "
                "and inclusion."
            ),
            "display_order": 1,
        },
    )


def remove_iaap_badge(apps, schema_editor):
    Badge = apps.get_model("portfolio", "Badge")
    Badge.objects.filter(title=BADGE_TITLE, badge_url=BADGE_URL).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0006_badge"),
    ]

    operations = [
        migrations.RunPython(add_iaap_badge, remove_iaap_badge),
    ]
