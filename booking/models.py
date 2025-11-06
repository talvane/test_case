from django.db import models
from django.utils.functional import cached_property
from django.db import models


class Class(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    date_time = models.DateTimeField()
    capacity = models.IntegerField()
    instructor = models.CharField(max_length=100) # FIXME: fk model instructor

    @cached_property
    def spots_left(self):
        booked_spots = Schedule.objects.filter(class_ref=self, status='scheduled').count()
        return self.capacity - booked_spots
    
    def save(self, *args, **kwargs):
        if hasattr(self, 'spots_left'):
            del self.spots_left
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Studant(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.name


class Schedule(models.Model):
    id = models.AutoField(primary_key=True)
    class_ref = models.ForeignKey(Class, on_delete=models.CASCADE)
    studant = models.ForeignKey(Studant, on_delete=models.CASCADE)
    date_time_scheduled = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='scheduled')  # e.g., scheduled, canceled
    cancellation_reason = models.CharField(max_length=255, blank=True, null=True)
    cancellation_date = models.DateTimeField(blank=True, null=True)
    attended = models.BooleanField(default=False)
