from rest_framework import serializers
from .models import User, ArtProduct, Commission

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'nombre_real', 'apodo', 'email', 'direccion', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class ArtProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArtProduct
        fields = '__all__'

class CommissionSerializer(serializers.ModelSerializer):
    pago_inicial_50 = serializers.SerializerMethodField()

    class Meta:
        model = Commission
        fields = '__all__'
        read_only_fields = ['precio_final', 'cliente']

    def get_pago_inicial_50(self, obj):
        # Calcula el depósito del 50% requerido
        return obj.precio_final * 0.5