from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    mobile_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

class Bike(models.Model):
    BIKE_TYPES = (
        ('premium', 'Premium'),
        ('standard', 'Standard'),
        ('scooty', 'Scooty'),
    )
    name = models.CharField(max_length=100)
    image_name = models.CharField(max_length=100)  # Filename in static/image/
    price_per_day = models.DecimalField(max_digits=8, decimal_places=2)
    price_per_week = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    price_per_month = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    bike_type = models.CharField(max_length=20, choices=BIKE_TYPES, default='standard')
    is_available = models.BooleanField(default=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    bike = models.ForeignKey(Bike, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking of {self.bike.name} by {self.user.username}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.mobile})"


class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = models.TextField(blank=True)
    asked_by = models.CharField(max_length=100, blank=True)
    is_published = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'FAQ'

    def __str__(self):
        return self.question


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    city = models.CharField(max_length=60)
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(5, 0, -1)])
    text = models.TextField(max_length=600)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.rating}"

    @property
    def verified(self):
        return self.user.bookings.filter(status='completed').exists()


class Activity(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=250)
    price = models.PositiveIntegerField()
    image_name = models.CharField(max_length=100, help_text="File name in static/image/")

    class Meta:
        verbose_name_plural = 'Activities'

    def __str__(self):
        return self.title
