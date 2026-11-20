from django.core.management.base import BaseCommand
from items.models import Category, Location
class Command(BaseCommand):
    help='Seed the standard categories and locations used by the demo.'
    def handle(self,*args,**options):
        for name in ['Mobile Phones','Laptops','Wallets','Keys','Documents','Bags','Books','Clothes','Accessories','Other']:
            Category.objects.get_or_create(name=name)
        for name in ['Computer College','Library','Parking','Cafeteria','Main Hall','Other']:
            Location.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS('Demo categories and locations are ready.'))
