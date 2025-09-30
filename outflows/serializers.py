from rest_framework import serializers
from outflows.models import Outflow


class OutflowSerialazer(serializers.ModelSerializer):

    class Meta:
        model = Outflow
        fields = '__all__'
