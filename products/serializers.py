from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    is_discounted = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = '__all__'
