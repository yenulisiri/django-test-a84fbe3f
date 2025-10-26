from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer

class CalculatorAPIView(APIView):
    def get(self, request):
        """
        Retrieves the current state of the calculator (result).
        """
        calculator, created = Calculator.objects.get_or_create(pk=1)  # Ensure only one calculator instance exists
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Performs a calculation based on the provided operation and numbers.
        """
        operation = request.data.get('operation')
        a = request.data.get('a')
        b = request.data.get('b')

        if not all([operation, a, b]):
            return Response({"error": "Missing operation or numbers"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            a = float(a)
            b = float(b)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        calculator, created = Calculator.objects.get_or_create(pk=1)

        try:
            if operation == 'add':
                result = calculator.add(a, b)
            elif operation == 'subtract':
                result = calculator.subtract(a, b)
            elif operation == 'multiply':
                result = calculator.multiply(a, b)
            elif operation == 'divide':
                result = calculator.divide(a, b)
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            calculator.result = result
            calculator.save()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "An unexpected error occurred"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request):
        """
        Clears the calculator state (resets the result to 0).
        """
        calculator, created = Calculator.objects.get_or_create(pk=1)
        calculator.clear()
        calculator.save()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data, status=status.HTTP_200_OK)