from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')  # Use the name defined in urls.py
        
    def test_get_endpoint(self):
        calculator = Calculator.objects.create(result=5.0)
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_endpoint_add(self):
        data = {'operation': 'add', 'a': 15.7, 'b': 3.2}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 18.9)

    def test_post_endpoint_subtract(self):
        data = {'operation': 'subtract', 'a': 20.0, 'b': -7.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 27.5)
    
    def test_post_endpoint_multiply(self):
        data = {'operation': 'multiply', 'a': 10.5, 'b': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 21.0)

    def test_post_endpoint_divide(self):
        data = {'operation': 'divide', 'a': 10.5, 'b': 2.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.2)

    def test_post_endpoint_invalid_operation(self):
        data = {'operation': 'invalid', 'a': 10, 'b': 5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid operation')

    def test_post_endpoint_division_by_zero(self):
        data = {'operation': 'divide', 'a': 10, 'b': 0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Cannot divide by zero.')

    def test_post_endpoint_invalid_number_format(self):
        data = {'operation': 'add', 'a': 'abc', 'b': 5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format')

    def test_post_endpoint_missing_operand(self):
        data = {'operation': 'add', 'a': 5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Missing operation or numbers')

    def test_delete_endpoint(self):
        calculator = Calculator.objects.create(result=10.0)
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
        calculator.refresh_from_db()
        self.assertEqual(calculator.result, 0.0)