from django.conf import settings
from django.db import migrations, models


def delete_legacy_todos(apps, schema_editor):
    todo = apps.get_model("tasks", "Todo")
    todo.objects.using(schema_editor.connection.alias).all().delete()


class Migration(migrations.Migration):
    dependencies = [
        ("tasks", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(delete_legacy_todos),
        migrations.AddField(
            model_name="todo",
            name="owner",
            field=models.ForeignKey(
                on_delete=models.CASCADE,
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
