from django.contrib import admin
# Register your models here.
from .models import TimeSlot, Table, Booking, ContactSubmission
from .models import TeamMember

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['start_time', 'end_time']
@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['table_number', 'capacity']
    list_filter = ['table_number', 'capacity']
    search_fields = ['table_number', 'capacity']
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['table', 'customer_name','customer_email','guests','time_slot','date','status']
    list_filter = ['table', 'customer_name','customer_email','guests','time_slot','date','status']
    search_fields = ['table', 'customer_name','customer_email','guests','time_slot','date','status']


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'order']
    list_editable = ['order']

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']
    list_filter = [ 'created_at']
    search_fields = ['name', 'email', 'message']
    readonly_fields = ['created_at']
