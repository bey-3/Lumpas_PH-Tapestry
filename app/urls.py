from django.urls import path
from . import views
from .views import (HomePageView, AboutPageView, DestinationListView, DestinationDetailView, DestinationCreateView,
                    DestinationUpdateView, DestinationDeleteView)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('', views.home, name='home'),
    path('tourist-spots/', views.destinations, name='destinations'),
    path('activities/', views.activities, name='activities'),
    path('travel-tips/', views.travel_tips, name='travel_tips'),
    path('events/', views.events, name='events'),
    path('gallery/', views.gallery, name='gallery'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('gallery/beaches/', views.gallery_beaches, name='gallery_beaches'),
    path('gallery/mountains/', views.gallery_mountains, name='gallery_mountains'),
    path('gallery/historical/', views.gallery_historical, name='gallery_historical'),
    path('gallery/waterfalls/', views.gallery_waterfalls, name='gallery_waterfall'),
    path('gallery/ecoparks/', views.gallery_ecoparks, name='gallery-ecopark'),
    path('gallery/food-markets/', views.gallery_food_markets, name='gallery_food_market'),
    path('destination/', DestinationListView.as_view(), name='destination_list'),
    path('destination/<int:pk>',  DestinationDetailView.as_view(), name='destination_detail'),
    path('destination/create',  DestinationCreateView.as_view(), name='destination_create'),
    path('destination/<int:pk>/delete',  DestinationDeleteView.as_view(), name='destination_delete'),
    path('destination/<int:pk>/edit',  DestinationUpdateView.as_view(), name='destination_update'),
]
