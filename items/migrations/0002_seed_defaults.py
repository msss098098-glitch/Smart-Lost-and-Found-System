from django.db import migrations

CATEGORIES = ['Mobile Phones','Laptops','Wallets','Keys','Documents','Bags','Books','Clothes','Accessories','Other']
LOCATIONS = ['Computer College','Library','Parking','Cafeteria','Main Hall','Other']

def seed_defaults(apps, schema_editor):
    Category = apps.get_model('items', 'Category')
    Location = apps.get_model('items', 'Location')
    for name in CATEGORIES:
        Category.objects.get_or_create(name=name)
    for name in LOCATIONS:
        Location.objects.get_or_create(name=name)

def reverse_defaults(apps, schema_editor):
    pass

class Migration(migrations.Migration):
    dependencies = [('items', '0001_initial')]
    operations = [migrations.RunPython(seed_defaults, reverse_defaults)]
