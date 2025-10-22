from rest_framework import serializers
from .models import Place, PlaceImage

class PlaceImageSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    class Meta:
        model = PlaceImage
        fields = ('url','caption','order')
    def get_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            return request.build_absolute_uri(obj.image.url) if request else obj.image.url
        return ''

class PlaceDetailSerializer(serializers.ModelSerializer):
    imgs = PlaceImageSerializer(source='images', many=True, read_only=True)
    coordinates = serializers.SerializerMethodField()
    class Meta:
        model = Place
        fields = ('place_id','title','description_short','description_long','imgs','coordinates')
    def get_coordinates(self, obj):
        return {'lat': obj.lat, 'lng': obj.lng}
