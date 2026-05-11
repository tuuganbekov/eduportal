# Serialization: Model Class > Python objects > JSON
from rest_framework import serializers


class CourseSerializer(serializers.Serializer):
    title = serializers.CharField()
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=9, decimal_places=2)
    is_published = serializers.BooleanField()
    created_at = serializers.DateTimeField(required=False)
    teacher = serializers.IntegerField(write_only=True)
