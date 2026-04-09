import os
import sys
import django

# Add the project root to sys.path
sys.path.append(os.getcwd())

from django.conf import settings
from django.test import RequestFactory
from django.contrib.auth.models import User
from django.urls import reverse

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_mgmt.settings')
django.setup()

from hotel.views import chat_room, CHAT_STORAGE
from hotel.models import ChatMessage

def verify_statelessness():
    print("Starting verification of stateless chat...")
    
    # 1. Clear existing storage and messages
    CHAT_STORAGE.clear()
    initial_db_count = ChatMessage.objects.count()
    print(f"Initial DB count: {initial_db_count}")
    
    # 2. Create a test user
    user, created = User.objects.get_or_create(username='testguest')
    if created:
        user.set_password('pass123')
        user.save()
        
    # Ensure there's at least one employee for the staff_user check
    staff, s_created = User.objects.get_or_create(username='teststaff')
    from hotel.models import EmployeeProfile
    EmployeeProfile.objects.get_or_create(user=staff, employee_id='EMP999')

    # 3. Mock a POST request to chat_room
    factory = RequestFactory()
    request = factory.post('/chat/', {'message': 'Hello from stateless test!'})
    request.user = user
    # Add messages middleware mock if needed, but chat_room doesn't use it for success
    from django.contrib.messages.storage.fallback import FallbackStorage
    setattr(request, '_messages', FallbackStorage(request))

    # 4. Call the view
    response = chat_room(request)
    print(f"Chat room response status: {response.status_code}")
    
    # 5. Verify CHAT_STORAGE
    if user.id in CHAT_STORAGE:
        messages = CHAT_STORAGE[user.id]
        print(f"Messages in CHAT_STORAGE: {len(messages)}")
        for m in messages:
            print(f" - {m['sender'].username}: {m['message']} (AI: {m['is_ai']})")
    else:
        print("FAILED: No messages in CHAT_STORAGE")
        return False

    # 6. Verify Database
    final_db_count = ChatMessage.objects.count()
    print(f"Final DB count: {final_db_count}")
    
    if final_db_count == initial_db_count:
        print("SUCCESS: No new messages stored in the database!")
    else:
        print(f"FAILED: {final_db_count - initial_db_count} new messages found in database.")
        return False
        
    return True

if __name__ == "__main__":
    success = verify_statelessness()
    if success:
        print("\nVerification PASSED.")
    else:
        print("\nVerification FAILED.")
        exit(1)
