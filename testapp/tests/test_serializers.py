from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create(result=10.0)
        
    def test_serializer_valid_data(self):
        serializer_data = {'result': 20.0}
        serializer = CalculatorSerializer(data=serializer_data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()  # It's important to save the data or create an instance
        self.assertEqual(calculator.result, 20.0)
        
        serializer = CalculatorSerializer(self.calculator)
        self.assertEqual(serializer.data['result'], 10.0)

    def test_serializer_invalid_data(self):
        serializer_data = {'result': 'abc'}
        serializer = CalculatorSerializer(data=serializer_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('result', serializer.errors)