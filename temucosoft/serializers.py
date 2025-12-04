from rest_framework import serializers
from .models import Sucursal, Proveedor, Producto
from .models import Stock

class SucursalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sucursal
        fields = '__all__'

class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = '__all__'

class ProductoSerializer(serializers.ModelSerializer):
    sucursal = SucursalSerializer(read_only=True)
    proveedor = ProveedorSerializer(read_only=True)
    sucursal_id = serializers.PrimaryKeyRelatedField(queryset=Sucursal.objects.all(), source='sucursal', write_only=True)
    proveedor_id = serializers.PrimaryKeyRelatedField(queryset=Proveedor.objects.all(), source='proveedor', write_only=True)

    class Meta:
        model = Producto
        fields = ['id', 'codigo', 'nombre', 'precio', 'stock', 'sucursal', 'proveedor', 'sucursal_id', 'proveedor_id']

class StockSerializer(serializers.ModelSerializer):
    producto = ProductoSerializer(read_only=True)
    sucursal = SucursalSerializer(read_only=True)
    producto_id = serializers.PrimaryKeyRelatedField(queryset=Producto.objects.all(), source='producto', write_only=True)
    sucursal_id = serializers.PrimaryKeyRelatedField(queryset=Sucursal.objects.all(), source='sucursal', write_only=True)

    class Meta:
        model = Stock
        fields = ['id', 'producto', 'sucursal', 'cantidad', 'producto_id', 'sucursal_id']
