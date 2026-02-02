"""
API tests for Order checkout and status update flows.
"""

from rest_framework.test import APITestCase
from rest_framework import status

from menu.models import FoodItem, Order

# =====================================================
class OrderAPITest(APITestCase):
    """
    Test suite for Order APIs:
    - Create order via checkout
    - Validate empty cart rejection
    - Update order status
    """

    def setUp(self):
        """
        Create sample food item for order tests.
        """
        self.food = FoodItem.objects.create(
            name="Burger",
            description="Test burger",
            price=100
        )

    def test_create_order(self):
        """
        Ensure an order is created successfully with valid items.
        """
        payload = {
            "customer_name": "Anjali",
            "phone": "9999999999",
            "address": "Bangalore",
            "items": [
                {
                    "food_id": self.food.id,
                    "quantity": 2
                }
            ]
        }

        response = self.client.post(
            "/api/checkout/",
            payload,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], "RECEIVED")

    def test_create_order_without_items(self):
        """
        Ensure order creation fails when no items are provided.
        """
        payload = {
            "customer_name": "Anjali",
            "phone": "9999999999",
            "address": "Bangalore",
            "items": []
        }

        response = self.client.post(
            "/api/checkout/",
            payload,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_update_order_status(self):
        """
        Ensure order status can be updated successfully.
        """
        order = Order.objects.create(
            customer_name="Anjali",
            phone="9999999999",
            address="Bangalore"
        )

        response = self.client.patch(
            f"/api/orders/{order.id}/status/",
            {"status": "PREPARING"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        order.refresh_from_db()
        self.assertEqual(order.status, "PREPARING")
