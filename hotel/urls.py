from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rooms/', views.room_list, name='room_list'),
    path('room/<int:pk>/', views.room_detail, name='room_detail'),
    path('book/<int:room_id>/', views.book_room, name='book_room'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('employee/signup/', views.employee_signup, name='employee_signup'),
    path('employee/dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('login-redirect/', views.login_success_redirect, name='login_success_redirect'),
    path('menu/', views.food_menu, name='food_menu'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='hotel/login.html'), name='login'),
    path('employee/login/', auth_views.LoginView.as_view(template_name='hotel/employee_login.html'), name='employee_login'),
    path('logout/', views.logout_view, name='logout'),
    path('chat/', views.chat_room, name='chat_room'),
    path('employee/chats/', views.employee_chat_list, name='employee_chat_list'),
    path('employee/chat/<int:user_id>/', views.employee_chat_detail, name='employee_chat_detail'),
    path('order/place/', views.place_order, name='place_order'),
    path('my-orders/', views.user_orders, name='user_orders'),
    path('employee/orders/', views.employee_orders, name='employee_orders'),
    path('employee/order/<int:order_id>/update/', views.update_order_status, name='update_order_status'),
    path('notifications/', views.notifications_list, name='notifications_list'),
    path('notifications/mark-read/<int:pk>/', views.mark_notification_read, name='mark_notification_read'),
    # API endpoints
    path('api/rooms/', views.room_api, name='room_api'),
    path('api/bookings/', views.booking_api, name='booking_api'),
    path('booking/<int:booking_id>/confirm-advance/', views.confirm_advance_payment, name='confirm_advance_payment'),
    path('booking/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('booking/<int:booking_id>/refund/', views.process_refund, name='process_refund'),
]
