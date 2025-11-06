from rest_framework import serializers
from .models import Class, Studant, Schedule


class ClassSerializer(serializers.ModelSerializer):
    spots_left = serializers.ReadOnlyField()
    
    class Meta:
        model = Class
        fields = '__all__'


class StudantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studant
        fields = '__all__'


class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = '__all__'
