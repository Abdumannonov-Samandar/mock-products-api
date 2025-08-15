from django.core.management.base import BaseCommand
from faker import Faker
import random
from products.models import Product
from django.core.files.base import ContentFile
import requests

fake = Faker()

# Tasodifiy mahsulot rasmlari uchun URL lar
SAMPLE_IMAGES = [
    "https://picsum.photos/600/400?random=1",
    "https://picsum.photos/600/400?random=2",
    "https://picsum.photos/600/400?random=3",
    "https://picsum.photos/600/400?random=4",
    "https://picsum.photos/600/400?random=5",
]

class Command(BaseCommand):
    help = "Seed the database with mock products"

    def add_arguments(self, parser):
        parser.add_argument('count', type=int, nargs='?', default=20, help="Number of products to create")

    def handle(self, *args, **options):
        count = options['count']
        self.stdout.write(self.style.WARNING(f"Creating {count} mock products..."))

        for _ in range(count):
            name = fake.catch_phrase()
            description = fake.paragraph(nb_sentences=3)
            original_price = round(random.uniform(10, 1000), 2)
            discount_price = original_price - round(original_price * random.uniform(0.05, 0.4), 2) if random.choice([True, False]) else None
            stock = random.randint(0, 50)
            category = random.choice(["Electronics", "Clothing", "Books", "Home", "Toys"])
            rating = round(random.uniform(1, 5), 1)

            # Tasodifiy rasm olish
            image_url = random.choice(SAMPLE_IMAGES)
            img_data = requests.get(image_url).content
            image_file = ContentFile(img_data, name=f"{fake.word()}.jpg")

            product = Product(
                name=name,
                description=description,
                original_price=original_price,
                discount_price=discount_price,
                stock=stock,
                category=category,
                rating=rating
            )
            product.image.save(f"{fake.word()}.jpg", image_file, save=True)

        self.stdout.write(self.style.SUCCESS(f"✅ Successfully created {count} products!"))
