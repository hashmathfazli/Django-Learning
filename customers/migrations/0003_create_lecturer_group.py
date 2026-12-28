from django.db import migrations


def create_lecturer_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.using(schema_editor.connection.alias).get_or_create(name="Lecturer")


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
        ("customers", "0002_alter_student_age"),
    ]

    operations = [migrations.RunPython(create_lecturer_group, migrations.RunPython.noop)]
