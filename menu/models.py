from django.db import models

# =====================================================
class FoodItem(models.Model):
    """
    Represents a food item available for ordering.

    Attributes:
        name (str): Name of the food item.
        description (str): Detailed description of the food.
        price (Decimal): Price of the food item.
        image (ImageField): Image of the food item.
        created_at (datetime): Timestamp when the item was created.
    """
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='food_images/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        """Return a human-readable representation of the food item."""
        return self.name

# =====================================================
class Order(models.Model):
    """
    Represents a customer's food order.

    Attributes:
        customer_name (str): Name of the customer placing the order.
        address (str): Delivery address.
        phone (str): Customer contact number.
        status (str): Current status of the order.
        created_at (datetime): Timestamp when the order was created.
    """

    STATUS_CHOICES = (
        ('RECEIVED', 'Order Received'),
        ('PREPARING', 'Preparing'),
        ('OUT', 'Out for Delivery'),
    )

    customer_name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='RECEIVED'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        """Return a readable identifier for the order."""
        return f"Order {self.id}"

# =====================================================
class OrderItem(models.Model):
    """
    Represents an individual food item within an order.

    Attributes:
        order (Order): The order this item belongs to.
        food (FoodItem): The food item being ordered.
        quantity (int): Quantity of the food item.
    """
    order = models.ForeignKey(
        Order,
        related_name='items',
        on_delete=models.CASCADE
    )
    food = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self) -> str:
        """Return a readable representation of the order item."""
        return f"{self.food.name} x {self.quantity}"
