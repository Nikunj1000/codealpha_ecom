from decimal import Decimal
from django.core.management.base import BaseCommand
from store.models import Product

SAMPLE_PRODUCTS = [
    {
        'title': 'Trail Running Shoes',
        'description': 'Lightweight shoes designed for off-road adventures.',
        'price': Decimal('89.99'),
        'image': 'https://picsum.photos/seed/shoes/300/200',
    },
    {
        'title': 'Everyday Backpack',
        'description': 'Durable backpack with padded laptop compartment.',
        'price': Decimal('59.50'),
        'image': 'https://picsum.photos/seed/bag/300/200',
    },
    {
        'title': 'Wireless Earbuds',
        'description': 'Noise-cancelling earbuds with 24-hour battery life.',
        'price': Decimal('129.00'),
        'image': 'https://picsum.photos/seed/earbuds/300/200',
    },
]


class Command(BaseCommand):
    help = 'Seed example products into MongoDB'

    def handle(self, *args, **options):
        if Product.objects.count():
            self.stdout.write(self.style.NOTICE('Products already exist, skipping.'))
            return
        for item in SAMPLE_PRODUCTS:
            Product(**item).save()
        self.stdout.write(self.style.SUCCESS(f'Seeded {len(SAMPLE_PRODUCTS)} products.'))
