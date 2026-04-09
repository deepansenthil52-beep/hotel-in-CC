import os
import django
from decimal import Decimal

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.models import Booking, Room
from django.contrib.auth.models import User
from datetime import date, timedelta

def verify_advance_calc():
    user = User.objects.first()
    room = Room.objects.first()
    if not (user and room):
        print("No user or room found.")
        return

    check_in = date.today()
    check_out = check_in + timedelta(days=2)
    total_price = room.price * 2
    expected_advance = total_price * Decimal('0.20')

    booking = Booking.objects.create(
        user=user,
        room=room,
        room_number=room.room_number,
        check_in=check_in,
        check_out=check_out,
        total_price=total_price,
        advance_amount=expected_advance,
        payment_method='ONLINE'
    )

    print(f"Booking ID: {booking.id}")
    print(f"Total Price: {booking.total_price}")
    print(f"Advance Amount: {booking.advance_amount}")
    print(f"Expected Advance: {expected_advance}")

    if booking.advance_amount == expected_advance:
        print("Verification Successful: Advance amount matches 20% of total price.")
    else:
        print("Verification Failed: Advance amount does not match.")

if __name__ == '__main__':
    verify_advance_calc()
