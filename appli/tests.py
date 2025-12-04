from rest_framework.test import APITestCase
from django.urls import reverse

class RecetteTests(APITestCase):

    def test_create_recette(self):
        url = reverse('recettes-list')  # /api/recettes/
        data = {
            'title': 'Test Recipe',
            'description': 'This is a test recipe.',
        }

        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['title'], data['title'])
