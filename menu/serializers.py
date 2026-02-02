from rest_framework import serializers
from .models import FoodItem, Order, OrderItem

# =====================================================
class FoodItemSerializer(serializers.ModelSerializer):
    """
    Serializer for FoodItem model.

    Adds a computed `image_url` field to return an absolute URL
    for the food image when a request context is available.
    """
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = FoodItem
        fields = [
            'id',
            'name',
            'description',
            'price',
            'image',
            'image_url',
            'created_at',
        ]

    def get_image_url(self, obj):
        """
        Build and return an absolute URL for the food image.

        Returns:
            str | None: Absolute image URL or None if not available.
        """
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None

# =====================================================
class CartItemSerializer(serializers.Serializer):
    """
    Serializer for validating cart items during checkout.

    Used only for input validation (write-only).
    """
    food_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

# =====================================================
class OrderItemReadSerializer(serializers.ModelSerializer):
    """
    Read-only serializer for OrderItem.

    Exposes the food name instead of the full food object.
    """
    food_name = serializers.CharField(source='food.name', read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            'food_name',
            'quantity',
        ]

# =====================================================
class CheckoutSerializer(serializers.ModelSerializer):
    """
    Serializer responsible for creating an Order along with its items.

    - Accepts cart items as input.
    - Creates Order and related OrderItem records.
    - Automatically sets initial order status.
    """
    items = CartItemSerializer(many=True, write_only=True)
    status = serializers.CharField(read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'customer_name',
            'phone',
            'address',
            'status',
            'items',
        ]

    def create(self, validated_data):
        """
        Create an Order and associated OrderItem records.

        Raises:
            ValidationError: If no items are provided in the order.
        """
        items = validated_data.pop("items")

        if not items:
            raise serializers.ValidationError(
                "Order must contain at least one item"
            )

        order = Order.objects.create(
            status="RECEIVED",
            **validated_data
        )

        for item in items:
            food = FoodItem.objects.get(id=item["food_id"])
            OrderItem.objects.create(
                order=order,
                food=food,
                quantity=item["quantity"]
            )

        return order

# =====================================================
class OrderStatusSerializer(serializers.ModelSerializer):
    """
    Serializer for retrieving order status and its items.
    """
    items = OrderItemReadSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'status',
            'items',
            'created_at',
        ]

# =====================================================
class OrderStatusUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating the status of an order.
    """
    class Meta:
        model = Order
        fields = ['status']
