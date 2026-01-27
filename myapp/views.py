from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import ColaCola
from .serializer import CocaColaSerializer

class CocaColaApiVIew(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                cola = ColaCola.objects.get(id=pk)
                ser = CocaColaSerializer(cola)
            except:
                return Response({
                    "message": "colacola not found"
                })
        else:
            cola = ColaCola.objects.all()
            ser = CocaColaSerializer(cola, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = CocaColaSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self,request,pk=None):
        if pk:
            cola = ColaCola.objects.filter(id=pk).first()
            data = CocaColaSerializer(cola,data=request.data)
            if data.is_valid():
                data.save()
                return Response({
                    "message" :"cocacola updated successfully",
                    "data": data.data
                })
            else:
                return Response(data.errors)                
        return Response({
            "message":"cocacola not found"
        }) 
    def delete(self,request,pk=None):
        if pk:
            try:
                cola = ColaCola.objects.get(id=pk)
                cola.delete()
                msg = "cocacola deleted successfully"
            except:
                msg = "cocacola not found"     
        return Response({
            "message": msg
        }) 
