from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import School,Student
from .serializer import SchoolSerializer,StudentSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.


class SchoolApiVIew(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                # schools = School.objects.filter(id=pk)
                school = School.objects.get(id=pk)
                ser = SchoolSerializer(school)
            except:
                return Response({
                    "message": "school not found"
                })
        else:
            schools = School.objects.all()
            ser = SchoolSerializer(schools, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = SchoolSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self,request,pk=None):
        if pk:
            school = School.objects.filter(id=pk).first()
            data = SchoolSerializer(school,data=request.data)
            if data.is_valid():
                data.save()
                return Response({
                    "message" :"school updated successfully",
                    "data": data.data
                })
            else:
                return Response(data.errors)                
        return Response({
            "message":"school not found"
        }) 
    def delete(self,request,pk=None):
        if pk:
            try:
                school = School.objects.get(id=pk)
                school.delete()
                msg = "school deleted successfully"
            except:
                msg = "school not found"     
        return Response({
            "message": msg
        }) 
            
class TestApiView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        return Response({
            "message": "Hello World"
        })

            
class StudentApiVIew(APIView):
    
    def get(self, request):
        students = Student.objects.all()
        ser = StudentSerializer(students, many=True)
        return Response(ser.data)

    def post(self,request):
        ser = StudentSerializer(request.data)
        msg = "ok"
        if ser.is_valid():
            ser.save()
            msg = "created successfully"           
        return Response({
            "massage": msg
        })
    
    def put(self,request,pk=None):
        if pk:
            school = Student.objects.filter(id=pk).first()
            data = StudentSerializer(school,data=request.data)
            if data.is_valid():
                data.save()
                return Response({
                    "message" :"student updated successfully",
                    "data": data.data
                })
            else:
                return Response(data.errors)                
        return Response({
            "message":"student not found"
        })            

    def delete(self,request,pk=None):
        if pk:
            try:
                students = School.objects.get(id=pk)
                students.delete()
                msg = "students deleted successfully"
            except:
                msg = "students not found"     
        return Response({
            "message": msg
        }) 