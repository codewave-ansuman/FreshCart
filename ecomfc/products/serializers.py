from rest_framework import serializers 
from .models import *

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product 
        fields = '__all__'
        #exclude = ['id','product_name']
        #if you wanna see all the ps exclude 

