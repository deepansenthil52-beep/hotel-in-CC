from django.contrib import admin
from .models import Room, CustomerProfile, Booking, FoodItem, EmployeeProfile, ChatMessage, Notification, FoodOrder, OrderItem, Amenity

admin.site.register(Amenity)
admin.site.register(ChatMessage)
admin.site.register(Notification)
admin.site.register(FoodOrder)
admin.site.register(OrderItem)

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'price', 'is_available')
    list_filter = ('room_type', 'is_available')
    search_fields = ('room_number',)

@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number')
    search_fields = ('user__username', 'phone_number')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'check_in', 'check_out', 'payment_status')
    list_filter = ('payment_status', 'check_in')
    search_fields = ('user__username', 'room__room_number')

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name',)

@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'employee_id', 'position', 'department')
    search_fields = ('user__username', 'employee_id', 'position')
