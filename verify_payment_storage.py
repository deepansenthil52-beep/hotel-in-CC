import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.models import Booking
from django.test import RequestFactory
from hotel.views import confirm_advance_payment
from django.contrib.auth.models import User
from django.contrib.messages.storage.fallback import FallbackStorage

def test_confirm_payment():
    booking = Booking.objects.filter(is_advance_paid=False).first()
    if not booking:
        print("No unpaid booking found.")
        return

    print(f"Testing confirmation for Booking ID: {booking.id}")
    print(f"Initial is_advance_paid: {booking.is_advance_paid}")

    factory = RequestFactory()
    request = factory.get(f'/booking/{booking.id}/confirm-advance/')
    request.user = booking.user
    
    # Add message support
    setattr(request, '_messages', FallbackStorage(request))
    
    response = confirm_advance_payment(request, booking.id)
    
    # Refresh from DB
    booking.refresh_from_db()
    
    print(f"Final is_advance_paid: {booking.is_advance_paid}")
    
    if booking.is_advance_paid:
        print("Verification Successful: Payment stored in database.")
    else:
        print("Verification Failed: Payment NOT stored.")

if __name__ == '__main__':
    test_confirm_payment()
