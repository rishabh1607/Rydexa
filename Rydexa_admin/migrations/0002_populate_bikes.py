from django.db import migrations

def populate_bikes(apps, schema_editor):
    Bike = apps.get_model('Rydexa_admin', 'Bike')
    
    bikes_data = [
        # Premium Bikes
        {
            'name': 'KTM Duke 390',
            'image_name': 'ktm390.jpg',
            'price_per_day': 1499.00,
            'price_per_week': 9500.00,
            'price_per_month': 35000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'A high-performance naked motorcycle with sporty characteristics.'
        },
        {
            'name': 'Suzuki Hayabusa',
            'image_name': 'suzuki-hayabusa-marketing-image-407990.webp',
            'price_per_day': 2999.00,
            'price_per_week': 18000.00,
            'price_per_month': 60000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Legendary sports touring bike with ultimate power and acceleration.'
        },
        {
            'name': 'Kawasaki Ninja ZX-6R',
            'image_name': 'kawasaki-ninja-650-bike-250x250.webp',
            'price_per_day': 2599.00,
            'price_per_week': 16000.00,
            'price_per_month': 55000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Track-ready performance bike for adrenaline seekers.'
        },
        {
            'name': 'BMW G310 RR',
            'image_name': 'images.jpg',
            'price_per_day': 1999.00,
            'price_per_week': 12000.00,
            'price_per_month': 42000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Super-sport styling with German engineering precision.'
        },
        {
            'name': 'Ducati Monster',
            'image_name': 'images (1).jpg',
            'price_per_day': 3299.00,
            'price_per_week': 21000.00,
            'price_per_month': 70000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Italian naked beast with aggressive street styling.'
        },
        {
            'name': 'Apache RR310',
            'image_name': 'aapachi.jpg',
            'price_per_day': 1699.00,
            'price_per_week': 10500.00,
            'price_per_month': 38000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Fitted with racing DNA and advanced aerodynamics.'
        },
        {
            'name': 'Yamaha R15 V4',
            'image_name': 'yamaha r15.jpg',
            'price_per_day': 1299.00,
            'price_per_week': 8000.00,
            'price_per_month': 30000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'The absolute segment leader in small-capacity track bikes.'
        },
        {
            'name': 'Interceptor 650',
            'image_name': 'intercreptor.jpg',
            'price_per_day': 1899.00,
            'price_per_week': 12000.00,
            'price_per_month': 40000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Classic modern twin-cylinder cruiser with retro looks.'
        },
        
        # Standard Bikes & Scooters
        {
            'name': 'Honda SP125',
            'image_name': 'bike12.jpg',
            'price_per_day': 1500.00,
            'price_per_week': 10000.00,
            'price_per_month': 35000.00,
            'bike_type': 'standard',
            'is_available': True,
            'description': 'Fuel-efficient and comfortable commuter bike.'
        },
        {
            'name': 'Hero Splendor',
            'image_name': 'bike7.jpg',
            'price_per_day': 1200.00,
            'price_per_week': 7500.00,
            'price_per_month': 25000.00,
            'bike_type': 'standard',
            'is_available': True,
            'description': 'India\'s most loved and reliable daily commuter.'
        },
        {
            'name': 'TVS XL 100',
            'image_name': 'bike6.jpg',
            'price_per_day': 800.00,
            'price_per_week': 5000.00,
            'price_per_month': 18000.00,
            'bike_type': 'standard',
            'is_available': True,
            'description': 'Heavy-duty moped for local commutes and carrying loads.'
        },
        {
            'name': 'Scooty',
            'image_name': 'bike5.jpg',
            'price_per_day': 300.00,
            'price_per_week': 1500.00,
            'price_per_month': 5000.00,
            'bike_type': 'scooty',
            'is_available': True,
            'description': 'Easy-to-ride automatic scooter, ideal for city traffic.'
        },
        {
            'name': 'Norton V4CR',
            'image_name': 'bike2.jpg.jpg',
            'price_per_day': 3500.00,
            'price_per_week': 20000.00,
            'price_per_month': 50000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Exclusive cafe racer bike built for ultimate performance.'
        },
        {
            'name': 'Royal Enfield',
            'image_name': 'bike4.jpg.jpg',
            'price_per_day': 3000.00,
            'price_per_week': 17500.00,
            'price_per_month': 40000.00,
            'bike_type': 'standard',
            'is_available': True,
            'description': 'Bullet cruiser with classic thumping sound.'
        },
        {
            'name': 'Z900',
            'image_name': 'bike1.jpg.jpeg',
            'price_per_day': 1500.00,
            'price_per_week': 10000.00,
            'price_per_month': 18000.00,
            'bike_type': 'premium',
            'is_available': True,
            'description': 'Super-naked Kawasaki bike with inline-four muscle.'
        },
        {
            'name': 'Raider',
            'image_name': 'bike11.jpg',
            'price_per_day': 2000.00,
            'price_per_week': 15000.00,
            'price_per_month': 30000.00,
            'bike_type': 'standard',
            'is_available': True,
            'description': 'Sporty commuter bike from TVS with digital console.'
        },
        {
            'name': 'Xstream',
            'image_name': 'bike10.jpg',
            'price_per_day': 1400.00,
            'price_per_week': 9000.00,
            'price_per_month': 28000.00,
            'bike_type': 'standard',
            'is_available': True,
            'description': 'Aggressive commuter bike from Hero.'
        }
    ]
    
    for bike_info in bikes_data:
        Bike.objects.create(**bike_info)

def reverse_populate(apps, schema_editor):
    Bike = apps.get_model('Rydexa_admin', 'Bike')
    Bike.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('Rydexa_admin', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(populate_bikes, reverse_populate),
    ]
