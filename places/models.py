from django.db import models
from django.utils.text import slugify
import uuid

def place_image_upload_to(instance, filename):
    return f'places/{instance.place.place_id}/{filename}'

class Place(models.Model):
    place_id = models.SlugField(max_length=100, unique=True, help_text='Unique ID used by frontend')
    title = models.CharField(max_length=255)
    description_short = models.CharField(max_length=512, blank=True)
    description_long = models.TextField(blank=True)  # HTML allowed
    lat = models.FloatField()
    lng = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class PlaceImage(models.Model):
    place = models.ForeignKey(Place, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to=place_image_upload_to)
    caption = models.CharField(max_length=255, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']
