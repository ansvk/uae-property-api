from rest_framework import serializers
from .models import Property
from .models import Favorite

class PropertySerializer(serializers.ModelSerializer):

    class Meta:
        model = Property
        fields = "__all__"
        read_only_fields = ['owner']

## Favorite class
class FavoriteSerializer(serializers.ModelSerializer):

    property = PropertySerializer(read_only=True)

    class Meta:
        model = Favorite
        fields = ['id', 'property', 'created_at']        