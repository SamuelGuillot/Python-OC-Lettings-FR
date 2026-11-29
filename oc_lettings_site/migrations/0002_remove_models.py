from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("lettings", "0002_copy_data"),
        ("profiles", "0002_copy_data"),
        ("oc_lettings_site", "0001_initial"),
    ]

    operations = [
        migrations.DeleteModel(name="Letting"),
        migrations.DeleteModel(name="Address"),
        migrations.DeleteModel(name="Profile"),
    ]
