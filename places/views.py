from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from .models import Place
from .serializers import PlaceDetailSerializer
from django.http import JsonResponse

class PlacesGeoJSONView(APIView):
    def get(self, request):
        features = []
        for p in Place.objects.all():
            features.append({
                'type': 'Feature',
                'properties': {
                    'title': p.title,
                    'place_id': p.place_id,
                    'detailsUrl': request.build_absolute_uri(f'/api/places/{p.place_id}/'),
                },
                'geometry': {
                    'type':'Point',
                    'coordinates':[p.lng, p.lat]
                }
            })
        return JsonResponse({'type':'FeatureCollection','features':features})

class PlaceDetailView(generics.RetrieveAPIView):
    queryset = Place.objects.all()
    lookup_field = 'place_id'
    serializer_class = PlaceDetailSerializer
