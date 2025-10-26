from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)
        
    def test_model_methods(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.add(5.5, 2.2), 7.7)
        self.assertEqual(calculator.subtract(5.5, 2.2), 3.3)
        self.assertEqual(calculator.multiply(5.5, 2.0), 11.0)
        self.assertEqual(calculator.divide(10.0, 2.0), 5.0)

        with self.assertRaises(ValueError) as context:
            calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

        calculator.result = 10.0
        self.assertEqual(calculator.get_result(), 10.0)
        calculator.clear()
        self.assertEqual(calculator.get_result(), 0.0)