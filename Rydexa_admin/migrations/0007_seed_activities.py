from django.db import migrations

DATA = [
    ('Day Trips', 'Explore beautiful places with guided tours.', 1499, 'day_trips.png'),
    ('Adventure', 'Experience thrilling outdoor adventures and exciting activities.', 2499, 'adventure.png'),
    ('Camping', 'Spend unforgettable nights under the stars with nature.', 1899, 'camping.png'),
    ('Trekking', 'Trek through breathtaking mountains and scenic trails.', 2199, 'trekking.png'),
    ('Water Sports', 'Enjoy thrilling water adventures with complete safety.', 2799, 'water_sports.png'),
    ('Bike Tours', 'Ride through breathtaking roads and unforgettable landscapes.', 2999, 'bike_tours.png'),
]


def seed(apps, schema_editor):
    Activity = apps.get_model('Rydexa_admin', 'Activity')
    for title, description, price, image in DATA:
        Activity.objects.get_or_create(title=title, defaults={
            'description': description, 'price': price, 'image_name': image})


class Migration(migrations.Migration):
    dependencies = [('Rydexa_admin', '0006_review_activity')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
