from django.urls import path
from .views import (
    FoodItemListCreateAPIView,
    FoodItemRetrieveUpdateDestroyAPIView,
    CheckoutAPIView,
    OrderStatusAPIView,
    OrderStatusUpdateAPIView
)

urlpatterns = [
    path('foods/', FoodItemListCreateAPIView.as_view(), name='food-list-create'),
    path('foods/<int:id>/', FoodItemRetrieveUpdateDestroyAPIView.as_view(), name='food-detail'),
    path('checkout/', CheckoutAPIView.as_view()),
    path('orders/<int:id>/', OrderStatusAPIView.as_view()),
    path('orders/<int:id>/status/', OrderStatusUpdateAPIView.as_view()),


]
