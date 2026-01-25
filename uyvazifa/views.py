from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Maktab, Oquvchi, Oqituvchi, Gurux
from .serializer import MaktabSerializer,OquvchiSerializer,OqituvchiSerializer,GuruxSerializer

class MaktabAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk=None):
        if pk:
            maktab = Maktab.objects.get(id=pk)
            return Response(MaktabSerializer(maktab).data)
        return Response(MaktabSerializer(Maktab.objects.all(), many=True).data)

    def post(self, request):
        serializer = MaktabSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def put(self, request, pk):
        maktab = Maktab.objects.get(id=pk)
        serializer = MaktabSerializer(maktab, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk):
        Maktab.objects.get(id=pk).delete()
        return Response(status=204)

class OquvchiAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk=None):
        if pk:
            return Response(OquvchiSerializer(Oquvchi.objects.get(id=pk)).data)
        return Response(OquvchiSerializer(Oquvchi.objects.all(), many=True).data)

    def post(self, request):
        serializer = OquvchiSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def put(self, request, pk):
        oquvchi = Oquvchi.objects.get(id=pk)
        serializer = OquvchiSerializer(oquvchi, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk):
        Oquvchi.objects.get(id=pk).delete()
        return Response(status=204)

class OqituvchiAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk=None):
        if pk:
            return Response(OqituvchiSerializer(Oqituvchi.objects.get(id=pk)).data)
        return Response(OqituvchiSerializer(Oqituvchi.objects.all(), many=True).data)

    def post(self, request):
        serializer = OqituvchiSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def put(self, request, pk):
        oqituvchi = Oqituvchi.objects.get(id=pk)
        serializer = OqituvchiSerializer(oqituvchi, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk):
        Oqituvchi.objects.get(id=pk).delete()
        return Response(status=204)

class GuruxAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk=None):
        if pk:
            return Response(GuruxSerializer(Gurux.objects.get(id=pk)).data)
        return Response(GuruxSerializer(Gurux.objects.all(), many=True).data)

    def post(self, request):
        serializer = GuruxSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def put(self, request, pk):
        gurux = Gurux.objects.get(id=pk)
        serializer = GuruxSerializer(gurux, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk):
        Gurux.objects.get(id=pk).delete()
        return Response(status=204)