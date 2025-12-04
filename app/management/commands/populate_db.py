from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from app.models import City, Building, Item, Delivery, NotificationSettings
from decimal import Decimal
import random
from datetime import datetime, timedelta


class Command(BaseCommand):
    help = 'Populează baza de date cu date de test'

    def handle(self, *args, **options):
        self.stdout.write('Se populează baza de date...')

        # Creare superuser dacă nu există
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('✓ Superuser creat: username=admin, password=admin123'))
        else:
            self.stdout.write(self.style.WARNING('⚠ Superuser există deja'))

        # Creare utilizatori normali
        users = []
        for i in range(1, 4):
            username = f'user{i}'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(username, f'user{i}@example.com', 'password123')
                users.append(user)
                self.stdout.write(self.style.SUCCESS(f'✓ User creat: {username}'))
            else:
                users.append(User.objects.get(username=username))

        # Creare orașe și clădiri
        cities_data = {
            'Bucuresti': ['Clădirea Centrală', 'Depozit Nord', 'Birou Sud'],
            'Cluj-Napoca': ['Cladirea Principală', 'Depozit Est'],
            'Timisoara': ['Birou Central', 'Depozit Vest'],
            'Iasi': ['Clădirea A', 'Clădirea B'],
            'Brasov': ['Depozit Central']
        }

        buildings = []
        for city_name, building_names in cities_data.items():
            city, created = City.objects.get_or_create(name=city_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Oraș creat: {city_name}'))

            for building_name in building_names:
                building, created = Building.objects.get_or_create(
                    city=city,
                    name=building_name,
                    defaults={
                        'address': f'Str. Exemplu nr. {random.randint(1, 100)}, {city_name}',
                        'lat': Decimal(str(44 + random.uniform(-1, 1))),
                        'lng': Decimal(str(26 + random.uniform(-1, 1)))
                    }
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f'✓ Clădire creată: {building_name} în {city_name}'))
                buildings.append(building)

        # Creare items
        items_data = [
            ('Laptop Dell XPS 15', 'LAPTOP-001', 5),
            ('Monitor Samsung 27"', 'MON-001', 10),
            ('Keyboard Logitech', 'KB-001', 20),
            ('Mouse Wireless', 'MS-001', 30),
            ('Desk Chair Executive', 'CHAIR-001', 8),
            ('Standing Desk', 'DESK-001', 5),
            ('Filing Cabinet', 'CAB-001', 6),
            ('Printer HP LaserJet', 'PRINT-001', 4),
            ('Paper A4 (Box)', 'PAPER-001', 50),
            ('Pens (Pack of 10)', 'PEN-001', 100),
            ('Notebooks (Pack of 5)', 'NOTE-001', 80),
            ('Whiteboard Large', 'WB-001', 10),
            ('Projector Epson', 'PROJ-001', 3),
            ('Conference Phone', 'PHONE-001', 6),
            ('Webcam HD', 'WEB-001', 15),
            ('USB Hub 7-Port', 'USB-001', 20),
            ('Extension Cable 5m', 'CABLE-001', 25),
            ('Network Switch 24-Port', 'SWITCH-001', 5),
            ('UPS 1000VA', 'UPS-001', 8),
            ('Server Rack', 'RACK-001', 2),
            ('Drill Set', 'DRILL-001', 10),
            ('Screwdriver Set', 'SCREW-001', 15),
            ('Measuring Tape', 'TAPE-001', 20),
            ('Coffee Machine', 'COFFEE-001', 5),
            ('Microwave', 'MICRO-001', 4),
        ]

        items_created = 0
        if users:
            admin_user = User.objects.get(username='admin')
            for item_name, sku, quantity in items_data:
                if not Item.objects.filter(owner=admin_user, sku=sku).exists():
                    building = random.choice(buildings)

                    Item.objects.create(
                        owner=admin_user,
                        name=item_name,
                        sku=sku,
                        quantity=quantity,
                        building_ref=building,
                        lat=building.lat,
                        lng=building.lng
                    )
                    items_created += 1

        self.stdout.write(self.style.SUCCESS(f'✓ {items_created} items create'))

        # Creare delivery-uri
        items = list(Item.objects.all())
        deliveries_created = 0
        if items:
            for i in range(10):
                item = random.choice(items)
                building = item.building_ref

                Delivery.objects.create(
                    item=item,
                    quantity=random.randint(5, 20),
                    status=random.choice(['in_progress', 'finished', 'cancelled']),
                    from_city=building.city.name if building else 'Bucuresti',
                    from_building=building.name if building else 'Cladirea Centrala',
                    from_address=building.address if building else 'Str. Exemplu nr. 1',
                    to_city=random.choice(['Bucuresti', 'Cluj-Napoca', 'Timisoara']),
                    to_building='Depozit',
                    to_address='Str. Destinatie nr. 1',
                    created_by='admin'
                )
                deliveries_created += 1

        self.stdout.write(self.style.SUCCESS(f'✓ {deliveries_created} deliveries create'))

        # Creare notificare pentru admin
        admin_user = User.objects.filter(username='admin').first()
        if admin_user:
            NotificationSettings.objects.get_or_create(user=admin_user)
            self.stdout.write(self.style.SUCCESS('✓ Notification settings create pentru admin'))

        self.stdout.write(self.style.SUCCESS('\n=== Baza de date a fost populată cu succes! ==='))
        self.stdout.write(self.style.SUCCESS('\nDate de autentificare:'))
        self.stdout.write(self.style.SUCCESS('  Superuser: admin / admin123'))
        self.stdout.write(self.style.SUCCESS('  Users: user1, user2, user3 / password123'))

