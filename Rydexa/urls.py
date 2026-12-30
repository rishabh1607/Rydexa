"""
URL configuration for Rydexa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage, name='home'),
    path('about/', views.about, name='about'),
    path('about.html', views.about),
    path('contact/', views.contact, name='contact'),
    path('contact.html', views.contact),
    path('activities/', views.activities, name='activities'),
    path('activities.html', views.activities),
    path('offers/', views.offers, name='offers'),
    path('offers.html', views.offers),
    path('pricing/', views.pricing, name='pricing'),
    path('pricing.html', views.pricing),
    path('holidays/', views.holidays, name='holidays'),
    path('holidays.html', views.holidays),
    path('travels/', views.travels, name='travels'),
    path('travels.html', views.travels),
    path('reviews/', views.reviews, name='reviews'),
    path('reviews.html', views.reviews),
    path('blogs/', views.blogs, name='blogs'),
    path('blogs.html', views.blogs),
    path('login/', views.login, name='login'),
    path('login.html', views.login),
    path('register/', views.register, name='register'),
    path('register.html', views.register),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('book/<int:bike_id>/', views.book_bike, name='book_bike'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/booking/<int:booking_id>/<str:action>/', views.admin_booking_action, name='admin_booking_action'),
    path('admin-dashboard/bike/add/', views.admin_add_bike, name='admin_add_bike'),
    path('admin-dashboard/bike/delete/<int:bike_id>/', views.admin_delete_bike, name='admin_delete_bike'),
    path('add-review/', views.add_review, name='add_review'),
    path('ask/', views.ask_question, name='ask_question'),
    path('chats/', views.chats, name='chats'),
    path('chats.html', views.chats),
]
    