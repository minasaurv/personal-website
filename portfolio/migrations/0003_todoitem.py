from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0001_initial"),
        ("portfolio", "0002_seed_portfolio_items"),
    ]

    operations = [
        migrations.CreateModel(
            name="TodoItem",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("text", models.CharField(max_length=180)),
                ("completed", models.BooleanField(default=False)),
                (
                    "show_on_chalkboard",
                    models.BooleanField(
                        default=True,
                        help_text="Show this item on the homepage chalkboard.",
                    ),
                ),
                ("display_order", models.PositiveIntegerField(default=100)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "ordering": ("display_order", "created_at"),
                "verbose_name": "TODO item",
                "verbose_name_plural": "TODO items",
            },
        ),
    ]
