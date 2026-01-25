from rest_framework.serializers import ModelSerializer
from .models import School,Student


class SchoolSerializer(ModelSerializer):
    
    class Meta:
        fields = '__all__'
        model = School

class StudentSerializer(ModelSerializer):
    class Meta:
        fields = '__all__'
        Model = Student
        
        