from rest_framework import serializers
from .models import Product, Order, OrderItem


class ProductSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    title = serializers.CharField()
    description = serializers.CharField(allow_blank=True, required=False)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    image = serializers.CharField(allow_blank=True, required=False)

    def to_representation(self, obj: Product):
        return {
            'id': str(obj.id),
            'title': obj.title,
            'description': obj.description,
            'price': str(obj.price_decimal),
            'image': obj.image,
        }


class OrderItemSerializer(serializers.Serializer):
    product = ProductSerializer()
    quantity = serializers.IntegerField()

    def to_representation(self, obj: OrderItem):
        return {
            'product': str(obj.product.id) if obj.product else None,
            'quantity': obj.quantity,
            'title': obj.product.title if obj.product else None,
            'price': str(obj.product.price_decimal) if obj.product else None,
        }


class OrderSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    user = serializers.CharField(allow_null=True)
    created_at = serializers.DateTimeField()
    paid = serializers.BooleanField()
    items = OrderItemSerializer(many=True)

    def to_representation(self, obj: Order):
        user = obj.user.username if obj.user else None
        return {
            'id': str(obj.id),
            'user': user,
            'created_at': obj.created_at,
            'paid': obj.paid,
            'items': [OrderItemSerializer().to_representation(item) for item in obj.items],
            'total': str(obj.total),
        }
