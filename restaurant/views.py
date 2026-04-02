from datetime import date

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (TemplateView, ListView,
                                  CreateView, UpdateView, DeleteView, FormView)

from restaurant.forms import BookingForm, ContactForm
from restaurant.models import Booking, TimeSlot, Table, TeamMember


class BookingListView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'restaurant/my_bookings.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        return Booking.objects.filter(customer_name=self.request.user)


class AvailabilityView(TemplateView):
    template_name = 'restaurant/availability.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        date_str = self.request.GET.get('date')
        selected_date = date.fromisoformat(date_str) if date_str\
            else date.today()

        tables = Table.objects.all().order_by('table_number')
        slots = TimeSlot.objects.all().order_by('start_time')

        booked_ids_per_slot = {}
        for slot in slots:
            booked_ids = set(
                Booking.objects.filter(
                    date=selected_date,
                    time_slot=slot,
                    status__in=['забронирован', 'подтвержден']
                ).values_list('table_id', flat=True)
            )
            booked_ids_per_slot[slot.id] = booked_ids

        matrix = []
        for table in tables:
            row = []
            for slot in slots:
                is_available = table.id not in booked_ids_per_slot.get(slot.id,
                                                                       set())
                row.append({
                    'table': table,
                    'slot': slot,
                    'is_available': is_available,
                })
            matrix.append(row)

        context['selected_date'] = selected_date
        context['tables'] = tables
        context['slots'] = slots
        context['matrix'] = matrix
        return context


class BookingCreateView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'restaurant/booking_form.html'
    success_url = reverse_lazy('my_bookings')

    def form_valid(self, form):
        booking = form.save(commit=False)
        booking.user = self.request.user
        booking.status = 'pending'
        booking.customer_name = self.request.user
        booking.customer_email = self.request.user.email
        booking.save()

        messages.success(self.request, 'Добавлен!')
        return super().form_valid(form)


class BookingUpdateView(LoginRequiredMixin, UpdateView):
    model = Booking
    form_class = BookingForm
    template_name = 'restaurant/booking_form.html'
    success_url = reverse_lazy('my_bookings')

    def get_queryset(self):
        return Booking.objects.filter(customer_name=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Обновлен!')
        return super().form_valid(form)


class BookingDeleteView(LoginRequiredMixin, DeleteView):
    model = Booking
    template_name = 'restaurant/booking_confirm_delete.html'
    success_url = reverse_lazy('my_bookings')

    def get_queryset(self):
        return Booking.objects.filter(customer_name=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Удален!')
        return super().delete(request, *args, **kwargs)


class TeamView(ListView):
    model = TeamMember
    template_name = 'restaurant/team.html'
    context_object_name = 'team_members'


class GoalsView(TemplateView):
    template_name = 'restaurant/goals.html'


class HistoryView(TemplateView):
    template_name = 'restaurant/history.html'


class ContactsView(TemplateView):
    template_name = 'restaurant/contacts.html'


class ServicesView(TemplateView):
    template_name = 'restaurant/services.html'


class DescriptionView(TemplateView):
    template_name = 'restaurant/description.html'


class ContactView(FormView):
    template_name = 'restaurant/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('description')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Спасибо за отзыв/сообщение.")
        return super().form_valid(form)
