from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Profile, Bike, Booking

class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile'

class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)

# Re-register UserAdmin to include Profile inline
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('name', 'price_per_day', 'bike_type', 'is_available')
    list_filter = ('bike_type', 'is_available')
    search_fields = ('name',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'bike', 'start_date', 'end_date', 'total_cost', 'status')
    list_filter = ('status', 'start_date', 'end_date')
    search_fields = ('user__username', 'bike__name')

from .models import ContactMessage
admin.site.register(ContactMessage)

from .models import FAQ


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'asked_by', 'is_published', 'order')
    list_editable = ('is_published', 'order')
    list_filter = ('is_published',)
    search_fields = ('question', 'answer')

from .models import Review, Activity


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'city', 'rating', 'is_published', 'created_at')
    list_editable = ('is_published',)


admin.site.register(Activity)
