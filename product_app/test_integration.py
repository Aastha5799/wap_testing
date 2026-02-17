from urllib import response
from django.test import TestCase
from django.urls import reverse
from product_app.models import Products

class ProductIntegrationTestCase(TestCase):
    def test_create_product_view(self):
        reverse("home"), 
        {'name': 'Integration Test Product', 'price': 100}
        
        self.assertEqual(response.status_code, 302)  # 302 = not found

        #cheap product should not exist due to save() logic
        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name="Cheap Product")