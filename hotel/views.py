from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout as django_logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Room, Booking, CustomerProfile, FoodItem, EmployeeProfile, ChatMessage, FoodOrder, OrderItem, Notification
from .forms import SignupForm, EmployeeSignupForm, UserEditForm, CustomerProfileForm, EmployeeProfileForm
from .ai_bot import generate_ai_response
from django.db import models
from django.utils import timezone
from django.contrib import messages
from django.http import JsonResponse
from datetime import datetime



def home(request):
    rooms = Room.objects.filter(is_available=True)[:3]
    return render(request, 'hotel/home.html', {'rooms': rooms})

def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'hotel/room_list.html', {'rooms': rooms})

def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'hotel/room_detail.html', {'room': room})

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            CustomerProfile.objects.create(
                user=user,
                full_name=form.cleaned_data.get('full_name'),
                phone_number=form.cleaned_data.get('phone_number'),
                address=form.cleaned_data.get('address')
            )
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')
    else:
        form = SignupForm()
    return render(request, 'hotel/signup.html', {'form': form})

def employee_signup(request):
    if request.method == 'POST':
        form = EmployeeSignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            EmployeeProfile.objects.create(
                user=user,
                full_name=form.cleaned_data.get('full_name'),
                position=form.cleaned_data.get('position'),
                department=form.cleaned_data.get('department')
            )
            login(request, user)
            messages.success(request, "Employee registration successful!")
            return redirect('employee_dashboard')
    else:
        form = EmployeeSignupForm()
    return render(request, 'hotel/employee_signup.html', {'form': form})

@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    if request.method == 'POST':
        check_in_str = request.POST.get('check_in')
        check_out_str = request.POST.get('check_out')
        
        try:
            check_in = datetime.strptime(check_in_str, "%Y-%m-%d").date()
            check_out = datetime.strptime(check_out_str, "%Y-%m-%d").date()
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('room_detail', pk=room.id)

        # Simple availability check
        overlapping_bookings = Booking.objects.filter(
            room=room,
            check_in__lt=check_out,
            check_out__gt=check_in
        ).exclude(payment_status='CANCELLED')
        
        if overlapping_bookings.exists():
            messages.error(request, "Room is not available for these dates.")
            return redirect('room_detail', pk=room.id)
            
        days = (check_out - check_in).days
        if days <= 0:
            messages.error(request, "Check-out must be after Check-in.")
            return redirect('room_detail', pk=room.id)
            
        total_price = days * room.price
        advance_amount = total_price * 20 / 100
        
        server_id = request.POST.get('room_server')
        room_server = None
        if server_id:
            room_server = get_object_or_404(EmployeeProfile, id=server_id)

        payment_method = request.POST.get('payment_method', 'OFFLINE')

        Booking.objects.create(
            user=request.user,
            room=room,
            room_number=room.room_number,
            room_server=room_server,
            check_in=check_in,
            check_out=check_out,
            total_price=total_price,
            advance_amount=advance_amount,
            payment_method=payment_method
        )
        messages.success(request, f"Booking successful! Total: ₹{total_price}. Advance: ₹{advance_amount}")
        return redirect('dashboard')
        
    servers = EmployeeProfile.objects.all()
    return render(request, 'hotel/booking_form.html', {'room': room, 'servers': servers})

@login_required
def dashboard(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'hotel/dashboard.html', {'bookings': bookings})

@login_required
def profile_view(request):
    is_employee = hasattr(request.user, 'employee_profile')
    profile = request.user.employee_profile if is_employee else request.user.customerprofile
    return render(request, 'hotel/profile.html', {
        'profile': profile,
        'is_employee': is_employee
    })

@login_required
def edit_profile(request):
    is_employee = hasattr(request.user, 'employee_profile')
    profile = request.user.employee_profile if is_employee else request.user.customerprofile
    
    if request.method == 'POST':
        user_form = UserEditForm(request.POST, instance=request.user)
        if is_employee:
            profile_form = EmployeeProfileForm(request.POST, request.FILES, instance=profile)
        else:
            profile_form = CustomerProfileForm(request.POST, request.FILES, instance=profile)
            
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')
    else:
        user_form = UserEditForm(instance=request.user)
        if is_employee:
            profile_form = EmployeeProfileForm(instance=profile)
        else:
            profile_form = CustomerProfileForm(instance=profile)
            
    return render(request, 'hotel/profile_edit.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'is_employee': is_employee
    })

def food_menu(request):
    food_items = FoodItem.objects.filter(is_available=True)
    return render(request, 'hotel/food_menu.html', {'food_items': food_items})

@login_required
def login_success_redirect(request):
    if hasattr(request.user, 'employee_profile'):
        return redirect('employee_dashboard')
    return redirect('dashboard')

def logout_view(request):
    django_logout(request)
    return redirect('home')

@login_required
def employee_dashboard(request):
    if not hasattr(request.user, 'employee_profile'):
        messages.error(request, "Access denied. Employee only.")
        return redirect('dashboard')
    
    today = timezone.now().date()
    # Bookings assigned to this employee
    assigned_bookings = Booking.objects.filter(
        room_server=request.user.employee_profile,
        check_out__gte=today
    ).exclude(payment_status='CANCELLED').select_related('room', 'user')
    
    # Cancelled bookings for visibility
    cancelled_bookings = Booking.objects.filter(
        payment_status='CANCELLED'
    ).select_related('room', 'user').order_by('-created_at')[:10]
    
    # Other active bookings for context
    other_active = Booking.objects.filter(
        check_in__lte=today,
        check_out__gte=today
    ).exclude(room_server=request.user.employee_profile).exclude(payment_status='CANCELLED').select_related('room', 'user')
    
    return render(request, 'hotel/employee_dashboard.html', {
        'assigned_bookings': assigned_bookings,
        'cancelled_bookings': cancelled_bookings,
        'other_active': other_active,
        'today': today
    })

@login_required
def chat_room(request):
    # For simplicity, users chat with a "staff" user (e.g., the first employee)
    staff_user = User.objects.filter(employee_profile__isnull=False).first()
    if not staff_user:
        messages.error(request, "No staff available at the moment.")
        return redirect('dashboard')

    # Get or create AI user
    ai_bot_user, _ = User.objects.get_or_create(
        username='HotelAssistant',
        defaults={'first_name': 'AI', 'last_name': 'Assistant'}
    )

    if request.method == 'POST':
        message_text = request.POST.get('message')
        if message_text:
            # Store guest message in database
            ChatMessage.objects.create(
                sender=request.user,
                receiver=staff_user,
                message=message_text,
                is_ai=False
            )
            
            # Create notification for staff
            Notification.objects.create(
                note_type='MESSAGE',
                message=f"New message from {request.user.username}: {message_text[:50]}...",
                link=f"/employee/chat/{request.user.id}/"
            )
            
            # Generate AI Response
            ai_reply = generate_ai_response(message_text)
            
            # Store AI message in database
            ChatMessage.objects.create(
                sender=ai_bot_user,
                receiver=request.user,
                message=ai_reply,
                is_ai=True
            )
            
            return redirect('chat_room')

    # Fetch messages between this user and staff/AI
    messages_list = ChatMessage.objects.filter(
        models.Q(sender=request.user) | models.Q(receiver=request.user)
    ).order_by('created_at')

    return render(request, 'hotel/chat.html', {
        'messages_list': messages_list,
        'staff_user': staff_user
    })

@login_required
def employee_chat_list(request):
    if not hasattr(request.user, 'employee_profile'):
        return redirect('dashboard')
    
    # Get users who have exchanged messages
    # We find all unique senders who are not staff or AI
    user_ids = ChatMessage.objects.exclude(sender__username='HotelAssistant').exclude(sender__employee_profile__isnull=False).values_list('sender_id', flat=True).distinct()
    users = User.objects.filter(id__in=user_ids)
    return render(request, 'hotel/employee_chat_list.html', {'users': users})

@login_required
def employee_chat_detail(request, user_id):
    if not hasattr(request.user, 'employee_profile'):
        return redirect('dashboard')
    
    chat_user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        message_text = request.POST.get('message')
        if message_text:
            # Store employee message in database
            ChatMessage.objects.create(
                sender=request.user,
                receiver=chat_user,
                message=message_text,
                is_ai=False
            )
            return redirect('employee_chat_detail', user_id=user_id)

    # Fetch messages between this user and staff/AI
    messages_list = ChatMessage.objects.filter(
        models.Q(sender=chat_user) | models.Q(receiver=chat_user)
    ).order_by('created_at')

    return render(request, 'hotel/employee_chat_detail.html', {
        'messages_list': messages_list,
        'chat_user': chat_user
    })

@login_required
def place_order(request):
    if request.method == 'POST':
        food_item_id = request.POST.get('food_item_id')
        quantity = int(request.POST.get('quantity', 1))
        food_item = get_object_or_404(FoodItem, id=food_item_id)
        
        # Try to find an active booking for this user
        today = timezone.now().date()
        booking = Booking.objects.filter(
            user=request.user, 
            check_in__lte=today, 
            check_out__gte=today
        ).exclude(payment_status='CANCELLED').first()

        # Create a new order
        order = FoodOrder.objects.create(
            user=request.user,
            booking=booking,
            total_price=food_item.price * quantity
        )
        OrderItem.objects.create(
            order=order,
            food_item=food_item,
            quantity=quantity,
            price=food_item.price
        )
        
        messages.success(request, f"Order placed successfully for {food_item.name}!")
        
        # Create notification for staff/admins
        Notification.objects.create(
            note_type='ORDER',
            message=f"New food order #{order.id} from {request.user.username}",
            link="/employee/orders/"
        )
        
        return redirect('food_menu')
    return redirect('food_menu')

@login_required
def user_orders(request):
    orders = FoodOrder.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'hotel/user_orders.html', {'orders': orders})

@login_required
def employee_orders(request):
    if not hasattr(request.user, 'employee_profile'):
        return redirect('dashboard')
    orders = FoodOrder.objects.all().order_by('-created_at')
    return render(request, 'hotel/employee_orders_final.html', {'orders': orders})

@login_required
def update_order_status(request, order_id):
    if not hasattr(request.user, 'employee_profile'):
        return redirect('dashboard')
    order = get_object_or_404(FoodOrder, id=order_id)
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(FoodOrder.STATUS_CHOICES):
            order.status = status
            order.save()
            messages.success(request, f"Order #{order.id} status updated to {status}.")
    return redirect('employee_orders')

@login_required
def notifications_list(request):
    if not hasattr(request.user, 'employee_profile') and not request.user.is_superuser:
        return redirect('dashboard')
    
    notifications = Notification.objects.all().order_by('-created_at')
    return render(request, 'hotel/notifications.html', {'notifications': notifications})

@login_required
def mark_notification_read(request, pk):
    notification = get_object_or_404(Notification, pk=pk)
    notification.is_read = True
    notification.save()
    if notification.link:
        return redirect(notification.link)
    return redirect('notifications_list')

def room_api(request):
    rooms = Room.objects.all()
    data = []
    for room in rooms:
        amenities = [a.name for a in room.amenities.all()]
        data.append({
            'id': room.id,
            'room_number': room.room_number,
            'room_type': room.get_room_type_display(),
            'price': float(room.price),
            'capacity': room.capacity,
            'is_available': room.is_available,
            'amenities': amenities,
            'description': room.description,
        })
    return JsonResponse({'rooms': data}, safe=False)

@login_required
def booking_api(request):
    if hasattr(request.user, 'employee_profile') or request.user.is_superuser:
        bookings = Booking.objects.all()
    else:
        bookings = Booking.objects.filter(user=request.user)
    
    data = []
    for b in bookings:
        food_orders = []
        for fo in b.food_orders.all():
            items = []
            for item in fo.items.all():
                items.append({
                    'food': item.food_item.name,
                    'quantity': item.quantity,
                    'price': float(item.price)
                })
            food_orders.append({
                'id': fo.id,
                'status': fo.status,
                'total': float(fo.total_price),
                'items': items
            })

        data.append({
            'id': b.id,
            'user': b.user.username,
            'room': b.room.room_number,
            'check_in': b.check_in.strftime('%Y-%m-%d'),
            'check_out': b.check_out.strftime('%Y-%m-%d'),
            'total_price': float(b.total_price),
            'payment_status': b.payment_status,
            'food_orders': food_orders
        })
    return JsonResponse({'bookings': data}, safe=False)

@login_required
def confirm_advance_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if not booking.is_advance_paid:
        booking.is_advance_paid = True
        # If it was an online payment, we'd normally have a redirect from a gateway
        # but here we're mocking the successful payment.
        booking.save()
        messages.success(request, f"Advance payment of ₹{booking.advance_amount} confirmed for Booking #{booking.id}!")
    return redirect('dashboard')

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if request.method == 'POST':
        if booking.payment_status != 'CANCELLED':
            reason = request.POST.get('cancellation_reason', 'No reason provided.')
            booking.payment_status = 'CANCELLED'
            booking.cancellation_reason = reason
            booking.save()
            
            # Notify staff
            Notification.objects.create(
                note_type='BOOKING',
                message=f"Booking #{booking.id} cancelled by {request.user.username}. Reason: {reason[:100]}",
                link=f"/api/bookings/"
            )
            
            # First Notification to Guest
            Notification.objects.create(
                user=request.user,
                note_type='BOOKING',
                message=f"Your booking #{booking.id} has been cancelled. Your refund of ₹{booking.advance_amount} will be processed within a few days.",
                link="/dashboard/"
            )
            
            messages.success(request, f"Booking #{booking.id} cancelled successfully.")
        else:
            messages.warning(request, f"Booking #{booking.id} is already cancelled.")
    return redirect('dashboard')

@login_required
def process_refund(request, booking_id):
    if not hasattr(request.user, 'employee_profile'):
        return redirect('dashboard')
        
    booking = get_object_or_404(Booking, id=booking_id, payment_status='CANCELLED')
    if not booking.is_refunded:
        booking.is_refunded = True
        booking.save()
        
        # Second Notification to Guest
        Notification.objects.create(
            user=booking.user,
            note_type='BOOKING',
            message=f"Success! Your refund of ₹{booking.advance_amount} for booking #{booking.id} has been processed and sent to your account.",
            link="/dashboard/"
        )
        messages.success(request, f"Refund for Booking #{booking.id} processed and guest notified.")
    return redirect('employee_dashboard')
