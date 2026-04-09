import os
import django
import json

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from django.test import RequestFactory
from hotel.views import room_api, booking_api
from django.contrib.auth.models import User

def test_apis():
    factory = RequestFactory()
    
    # Test Room API
    request = factory.get('/api/rooms/')
    response = room_api(request)
    rooms_data = json.loads(response.content)
    print("Room API Response (Subset):")
    for room in rooms_data['rooms'][:2]:
        print(f"Room {room['room_number']}: {room['amenities']}")
    
    # Test Booking API (needs login)
    user = User.objects.first()
    if user:
        request = factory.get('/api/bookings/')
        request.user = user
        response = booking_api(request)
        bookings_data = json.loads(response.content)
        print("\nBooking API Response (Subset):")
        for booking in bookings_data['bookings'][:2]:
            print(f"Booking ID {booking['id']}: User {booking['user']}, Room {booking['room']}")
    else:
        print("\nNo user found to test Booking API.")

if __name__ == '__main__':
    test_apis()
