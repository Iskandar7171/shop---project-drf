from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Market,Phone
from .serializer import MarketSerializer,PhoneSerializer

class MarketAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk=None):
        if pk:
            market = Market.objects.get(id=pk)
            return Response(MarketSerializer(market).data)
        return Response(MarketSerializer(Market.objects.all(), many=True).data)

    def post(self, request):
        serializer = MarketSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def put(self, request, pk = None):
        if pk:
            market = Market.objects.filter(id=pk).first()
            data = MarketSerializer(market,data=request.data)
            if data.is_valid():
                data.save()
                return Response({
                    "message" :"market updated successfully",
                    "data": data.data
                })
            else:
                return Response(data.errors)                
        return Response({
            "message":"market not found"
        }) 
        
    def delete(self,request,pk=None):
        if pk:
            try:
                market = Market.objects.get(id=pk)
                market.delete()
                msg = "market deleted successfully"
            except:
                msg = "market not found"     
        return Response({
            "message": msg
        }) 

class PhoneAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk=None):
        if pk:
            return Response(PhoneSerializer(Phone.objects.get(id=pk)).data)
        return Response(PhoneSerializer(Phone.objects.all(), many=True).data)

    def post(self, request):
        serializer = PhoneSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def put(self, request, pk):
        if pk:
            phone = Phone.objects.filter(id=pk).first()
            data = PhoneSerializer(phone,data=request.data)
            if data.is_valid():
                data.save()
                return Response({
                    "message" :"phone updated successfully",
                    "data": data.data
                })
            else:
                return Response(data.errors)                
        return Response({
            "message":"phone not found"
        }) 


    def delete(self,request,pk=None):
        if pk:
            try:
                phone = Phone.objects.get(id=pk)
                phone.delete()
                msg = "phone deleted successfully"
            except:
                msg = "phone not found"     
        return Response({
            "message": msg
        }) 