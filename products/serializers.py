from rest_framework import serializers
from products.models import Product


class ProductSerialazer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = '__all__'
