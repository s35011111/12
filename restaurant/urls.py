from django.urls import path
from . import views

urlpatterns = [
    path('availability/',
         views.AvailabilityView.as_view(), name='availability'),
    path('team_members/', views.TeamView.as_view(), name='team_members'),
    path('goals/', views.GoalsView.as_view(), name='goals'),
    path('history/', views.HistoryView.as_view(), name='history'),
    path('contacts/', views.ContactsView.as_view(), name='contacts'),
    path('services/', views.ServicesView.as_view(), name='services'),
    path('description/', views.DescriptionView.as_view(), name='description'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('',  views.DescriptionView.as_view(), name='description'),
    path('my-bookings/', views.BookingListView.as_view(), name='my_bookings'),
    path('create_booking/',
         views.BookingCreateView.as_view(), name='create_booking'),
    path('my-bookings/<int:pk>/booking_update/',
         views.BookingUpdateView.as_view(),
         name='booking_update'),
    path('my-bookings/<int:pk>/delete/',
         views.BookingDeleteView.as_view(),
         name='booking_delete'),

]
