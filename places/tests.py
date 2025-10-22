from django.test import TestCase
from .models import Place

class PlaceModelTest(TestCase):
    def test_create_place(self):
        p = Place.objects.create(place_id='t1', title='T1', lat=1.0, lng=2.0)
        self.assertEqual(p.title, 'T1')
