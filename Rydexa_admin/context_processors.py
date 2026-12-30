from .models import FAQ, Review, Activity


def faqs(request):
    return {'faqs': FAQ.objects.filter(is_published=True).exclude(answer=''),
            'reviews': Review.objects.filter(is_published=True).select_related('user'),
            'activities': Activity.objects.all()}
