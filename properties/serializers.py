from rest_framework import serializers
from .models import Property, Favorite, Booking


# Property Serializer
class PropertySerializer(serializers.ModelSerializer):

    class Meta:
        model = Property
        fields = "__all__"
        read_only_fields = ['owner']


# Favorite Serializer
class FavoriteSerializer(serializers.ModelSerializer):

    property = PropertySerializer(read_only=True)

    class Meta:
        model = Favorite
        fields = ['id', 'property', 'created_at']


# Booking Serializer
class BookingSerializer(serializers.ModelSerializer):

    # Property details response-il display cheyyan
    property = PropertySerializer(read_only=True)

    # Booking create cheyyumbol property ID accept cheyyan
    property_id = serializers.PrimaryKeyRelatedField(
        queryset=Property.objects.all(),
        source='property',
        write_only=True
    )

    class Meta:
        model = Booking
        fields = [
            'id',
            'property',
            'property_id',
            'message',
            'status',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'status',
            'created_at',
            'updated_at'
        ]