from django.conf import settings
from django.db import models

# Create your models here.


class TimeSlot(models.Model):
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.start_time}"


class Table(models.Model):
    table_number = models.CharField(max_length=10)
    capacity = models.PositiveSmallIntegerField()

    def __str__(self):
        return f" № {self.table_number}({self.capacity})"


class Booking(models.Model):

    STATUS_CHOICES = [
    ('забронирован', 'Забронирован'),
    ('подтвержден', 'Подтвержден'),
    ('отменен', 'Отменен')

]
    table = models.ForeignKey(Table,
                              on_delete=models.CASCADE,
                              related_name='bookings')
    customer_name = models.ForeignKey(settings.AUTH_USER_MODEL,
                                      on_delete=models.CASCADE,
                                      related_name='bookings')
    customer_email = models.EmailField()

    guests = models.PositiveSmallIntegerField()
    time_slot = models.ForeignKey(TimeSlot,
                                  on_delete=models.CASCADE,
                                  related_name='bookings')
    date = models.DateField()

    status = models.CharField(max_length=20,
                              choices=STATUS_CHOICES,
                              default='забронирован')

    class Meta:
        unique_together = ('table', 'date', 'time_slot')

    def __str__(self):
        return (f"клиент {self.customer_name}; № стола"
                f" {self.table}; дата {self.date}; время {self.time_slot}")




class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)  # optional
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.created_at}"

    class Meta:
        ordering = ['-created_at']
