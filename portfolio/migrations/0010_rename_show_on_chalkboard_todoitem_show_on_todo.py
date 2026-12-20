from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0009_badge_date_obtained_badge_expiration_date"),
    ]

    operations = [
        migrations.RenameField(
            model_name="todoitem",
            old_name="show_on_chalkboard",
            new_name="show_on_todo",
        ),
        migrations.AlterField(
            model_name="todoitem",
            name="show_on_todo",
            field=models.BooleanField(
                default=True,
                help_text="Show this item on the homepage todo list.",
            ),
        ),
    ]
