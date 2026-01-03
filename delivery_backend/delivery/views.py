from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .models import Trip, ELDLogs, FuelStop, DailyLogSheet
from .serializers import (
    TripSerializer, TripCreateSerializer, 
    ELDLogSerializer, FuelStopSerializer,
    DailyLogSheetSerializer
)

class TripViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Trip.objects.filter(driver=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'create':
            return TripCreateSerializer
        return TripSerializer
    
    def perform_create(self, serializer):
        serializer.save(driver=self.request.user)


class ELDLogViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ELDLogSerializer

    def get_queryset(self):
        return ELDLogs.objects.filter(trip__driver=self.request.user)


class FuelStopViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = FuelStopSerializer

    def get_queryset(self):
        return FuelStop.objects.filter(trip__driver=self.request.user)
    

class DailyLogSheetViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = DailyLogSheetSerializer
    
    def get_queryset(self):
        return DailyLogSheet.objects.filter(trip__driver=self.request.user)
