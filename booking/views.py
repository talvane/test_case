from rest_framework import generics
from .models import Class, Studant, Schedule
from .serializers import ClassSerializer, StudantSerializer, ScheduleSerializer
from rest_framework import serializers


class ClassBookingListCreateView(generics.ListCreateAPIView):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer


class StudantBookingListCreateView(generics.ListCreateAPIView):
    queryset = Studant.objects.all()
    serializer_class = StudantSerializer


class ScheduleBookingListCreateView(generics.ListCreateAPIView):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

    def perform_create(self, serializer):
        # Check if the class has available spots
        class_instance = serializer.validated_data['class_ref']
        if class_instance.spots_left <= 0:
            raise serializers.ValidationError("Class is fully booked.")

        # Create the schedule
        serializer.save()
        