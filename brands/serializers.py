from rest_framework import serializers
from brands.models import Brand


class BrandSerialazer(serializers.ModelSerializer):

    class Meta:
        model = Brand
        fields = '__all__'
