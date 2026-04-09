import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.models import Room, Amenity

def seed_amenities():
    amenities_data = [
        ('WiFi', 'fa-wifi'),
        ('TV', 'fa-tv'),
        ('AC', 'fa-snowflake'),
        ('Minibar', 'fa-glass-martini'),
        ('Room Service', 'fa-concierge-bell'),
    ]
    
    for name, icon in amenities_data:
        Amenity.objects.get_or_create(name=name, icon=icon)
    
    print("Amenities seeded successfully.")
    
    # Link to some rooms
    rooms = Room.objects.all()
    if rooms.exists():
        wifi = Amenity.objects.get(name='WiFi')
        ac = Amenity.objects.get(name='AC')
        
        for room in rooms:
            room.amenities.add(wifi, ac)
            print(f"Added WiFi and AC to Room {room.room_number}")
    else:
        print("No rooms found to link amenities.")

if __name__ == '__main__':
    seed_amenities()
