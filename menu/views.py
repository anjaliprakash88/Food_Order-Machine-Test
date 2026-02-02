"""
API views for food items and order management.

This module contains:
- CRUD APIs for FoodItem
- Checkout API for creating orders
- APIs for retrieving and updating order status
"""

from rest_framework import generics

from .models import FoodItem, Order
from .serializers import (
    FoodItemSerializer,
    CheckoutSerializer,
    OrderStatusSerializer,
    OrderStatusUpdateSerializer,
)

# =====================================================
class FoodItemListCreateAPIView(generics.ListCreateAPIView):
    """
    GET  : List all available food items
    POST : Create a new food item
    """

    queryset = FoodItem.objects.all()
    serializer_class = FoodItemSerializer

    def get_serializer_context(self):
        """
        Add request object to serializer context
        (used for building absolute image URLs).
        """
        return {"request": self.request}

# =====================================================
class FoodItemRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):
    """
    GET    : Retrieve a single food item by ID
    PUT    : Update a food item
    PATCH  : Partially update a food item
    DELETE : Delete a food item
    """

    queryset = FoodItem.objects.all()
    serializer_class = FoodItemSerializer
    lookup_field = "id"

    def get_serializer_context(self):
        """
        Add request object to serializer context.
        """
        return {"request": self.request}

# =====================================================
class CheckoutAPIView(generics.CreateAPIView):
    """
    POST : Create a new order (checkout)

    Accepts:
    - customer_name
    - phone
    - address
    - list of food items with quantities

    Returns:
    - Order ID
    - Order status
    """

    queryset = Order.objects.all()
    serializer_class = CheckoutSerializer

# =====================================================
class OrderStatusAPIView(generics.RetrieveAPIView):
    """
    GET : Retrieve order status and items by order ID
    """

    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializer
    lookup_field = "id"

# =====================================================
class OrderStatusUpdateAPIView(generics.UpdateAPIView):
    """
    PATCH : Update the status of an existing order

    Allowed statuses:
    - RECEIVED
    - PREPARING
    - OUT
    """

    queryset = Order.objects.all()
    serializer_class = OrderStatusUpdateSerializer
    lookup_field = "id"
