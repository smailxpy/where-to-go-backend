from django.urls import path
from .views import PlacesGeoJSONView, PlaceDetailView

urlpatterns = [
    path('geojson/', PlacesGeoJSONView.as_view(), name='places-geojson'),
    path('<slug:place_id>/', PlaceDetailView.as_view(), name='place-detail'),
]
