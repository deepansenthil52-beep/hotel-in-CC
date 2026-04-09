import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.models import Room

def seed_rooms():
    rooms_data = [
        {
            'room_number': '101',
            'room_type': 'SINGLE',
            'price': 1500.00,
            'capacity': 1,
            'is_available': True,
            'description': 'A cozy single room for business travelers.'
        },
        {
            'room_number': '102',
            'room_type': 'DOUBLE',
            'price': 2500.00,
            'capacity': 2,
            'is_available': False,
            'description': 'Luxurious double room with a city view.'
        },
        {
            'room_number': '201',
            'room_type': 'SUITE',
            'price': 5000.00,
            'capacity': 4,
            'is_available': True,
            'description': 'Extended suite with private lounge and premium amenities.'
        },
        {
            'room_number': '301',
            'room_type': 'DELUXE',
            'price': 8000.00,
            'capacity': 2,
            'is_available': True,
            'description': 'Our finest deluxe room with high-end furniture and ocean views.'
        }
    ]

    for data in rooms_data:
        Room.objects.get_or_create(room_number=data['room_number'], defaults=data)
    
    print("Rooms seeded successfully.")

if __name__ == "__main__":
    seed_rooms()
