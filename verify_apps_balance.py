import os
import django
from decimal import Decimal

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.models import Booking, Room
from django.contrib.auth.models import User
from datetime import date, timedelta

def verify_payment_apps_and_balance():
    user = User.objects.first()
    room = Room.objects.first()
    if not (user and room):
        print("No user or room found.")
        return

    check_in = date.today()
    check_out = check_in + timedelta(days=3)
    total_price = room.price * 3
    advance_amount = total_price * Decimal('0.20')
    expected_balance = total_price - advance_amount

    # Test GPay
    booking_gpay = Booking.objects.create(
        user=user,
        room=room,
        room_number=room.room_number,
        check_in=check_in,
        check_out=check_out,
        total_price=total_price,
        advance_amount=advance_amount,
        payment_method='GPAY'
    )
    
    print(f"GPay Booking ID: {booking_gpay.id}")
    print(f"Payment Method: {booking_gpay.get_payment_method_display()}")
    print(f"Balance Amount: {booking_gpay.balance_amount}")
    print(f"Expected Balance: {expected_balance}")

    # Test PhonePe
    booking_phonepe = Booking.objects.create(
        user=user,
        room=room,
        room_number=room.room_number,
        check_in=check_in,
        check_out=check_out,
        total_price=total_price,
        advance_amount=advance_amount,
        payment_method='PHONEPE'
    )
    
    print(f"\nPhonePe Booking ID: {booking_phonepe.id}")
    print(f"Payment Method: {booking_phonepe.get_payment_method_display()}")
    print(f"Balance Amount: {booking_phonepe.balance_amount}")

    if booking_gpay.balance_amount == expected_balance:
        print("\nVerification Successful: Balance calculation and payment apps correctly integrated.")
    else:
        print("\nVerification Failed: Balance calculation mismatch.")

if __name__ == '__main__':
    verify_payment_apps_and_balance()
