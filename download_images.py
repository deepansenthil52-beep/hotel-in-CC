import os
import django
import urllib.request

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.models import Room

def download_and_update():
    media_path = os.path.join('media', 'room_images')
    if not os.path.exists(media_path):
        os.makedirs(media_path)

    images = {
        'SINGLE': ('single_room.jpg', 'https://images.unsplash.com/photo-1631049307264-da0ec9d70304?q=80&w=1000&auto=format&fit=crop'),
        'DOUBLE': ('double_room.jpg', 'https://images.unsplash.com/photo-1566665797739-1674de7a421a?q=80&w=1000&auto=format&fit=crop'),
        'SUITE': ('suite_room.jpg', 'https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?q=80&w=1000&auto=format&fit=crop'),
        'DELUXE': ('deluxe_room.jpg', 'https://images.unsplash.com/photo-1590490360182-c33d57733427?q=80&w=1000&auto=format&fit=crop'),
    }

    print("Downloading images...")
    for room_type, (filename, url) in images.items():
        filepath = os.path.join(media_path, filename)
        try:
            print(f"Downloading {room_type} image...")
            urllib.request.urlretrieve(url, filepath)
            print(f"Saved to {filepath}")
            
            # Update all rooms of this type
            Room.objects.filter(room_type=room_type).update(image=f'room_images/{filename}')
        except Exception as e:
            print(f"Failed to download {room_type}: {e}")

    print("Database updated with image paths.")

if __name__ == "__main__":
    download_and_update()
