from rest_framework import serializers
from .models import ColaCola

class CocaColaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ColaCola
        fields = "__all__"