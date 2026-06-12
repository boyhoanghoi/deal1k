from django.test import TestCase
from django.urls import reverse
from .models import Product


class ProductListTests(TestCase):
    def test_product_list_page_loads(self):
        Product.objects.create(name='Test deal', shopee_link='https://s.shopee.vn/test', order=1)
        response = self.client.get(reverse('products:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test deal')
