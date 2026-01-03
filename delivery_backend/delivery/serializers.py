from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Trip, ELDLogs, FuelStop, DailyLogSheet

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 
            'username', 
            'email', 
            'first_name', 
            'last_name'
        ]

class TripSerializer(serializers.ModelSerializer):
    driver = UserSerializer(read_only=True)
    
    class Meta:
        model = Trip
        fields = [
            'driver',
            'created',
            'updated',
            'status',
            'current_location_lat',
            'current_location_lng',
            'pickup_location_lat',
            'pickup_location_lng',
            'dropoff_location_lat',
            'dropoff_location_lng',
            'current_cycle_used',
        ]
        read_only_fields = ['driver', 'created', 'updated', 'status']

class TripCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trip
        fields = [
            'current_location_lat', 'current_location_lng',
            'pickup_location_lat', 'pickup_location_lng',
            'dropoff_location_lat', 'dropoff_location_lng',
            'current_cycle_used'
        ]

class ELDLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ELDLogs
        fields = [
            'trip',
            'log_type',
            'start_time',
            'end_time',
            'duration_hours',
            'location_lat',
            'location_lng',
            'remarks',
        ]
        read_only_fields = ['trip']

class FuelStopSerializer(serializers.ModelSerializer):
    class Meta:
        model = FuelStop
        fields = [
            'trip',
            'location_name',
            'location_lat',
            'location_lng',
            'odometer_reading',
            'gallons',
            'timestamp',
        ]
        read_only_fields = ['trip']

class DailyLogSheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyLogSheet
        fields = [
            'trip',
            'date',
            'driver_name',
            'total_miles',
            'driving_hours',
            'on_duty_hours',
            'off_duty_hours',
            'sleeper_berth_hours',
            'violations',
            'notes',
        ]
        read_only_fields = ['trip']