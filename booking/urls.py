from django.urls import path

from .views import ClassBookingListCreateView, StudantBookingListCreateView, ScheduleBookingListCreateView

urlpatterns = [
    path('gym_classes/', ClassBookingListCreateView.as_view(), name='class-booking-list-create'),
    path('studants/', StudantBookingListCreateView.as_view(), name='studant-booking-list-create'),
    path('schedule/', ScheduleBookingListCreateView.as_view(), name='schedule-booking-list-create'),
]
