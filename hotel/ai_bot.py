import random

def generate_ai_response(message):
    message = message.lower()
    
    # Greeting
    if any(word in message for word in ['hello', 'hi', 'hey', 'greetings']):
        return "Hello! Welcome to Hotel Luxe. I'm your virtual assistant. How can I help you today?"
    
    # Check-in / Check-out
    if 'check-in' in message or 'check in' in message or 'check-out' in message or 'check out' in message:
        return "Our standard check-in time is 2:00 PM and check-out is at 12:00 PM. Early check-in is subject to availability."
    
    # Rooms
    if 'room' in message or 'accommodation' in message or 'stay' in message:
        if 'single' in message:
            return "Our Single Rooms are perfect for solo travelers, featuring a comfortable bed and modern amenities for ₹2500 per night."
        if 'double' in message:
            return "Double Rooms offer spacious comfort for two, with a king-size bed and city views for ₹4500 per night."
        if 'suite' in message:
            return "Our Luxury Suites provide the ultimate experience with a separate living area and premium services for ₹12000 per night."
        return "We offer Single, Double, Deluxe, and Suite rooms. You can view all options and book directly from the 'Rooms' section in the menu!"
    
    # Food / Dining
    if 'food' in message or 'eat' in message or 'dining' in message or 'restaurant' in message or 'menu' in message:
        return "We have an excellent multi-cuisine restaurant. You can browse our menu and even order directly to your room from the 'Dining' section!"
    
    # Wi-Fi / Internet
    if 'wifi' in message or 'wi-fi' in message or 'internet' in message:
        return "Complimentary high-speed Wi-Fi is available for all guests throughout the hotel premises. No password required for the guest network."
    
    # Parking
    if 'parking' in message or 'car' in message:
        return "We offer free secured parking for all our staying guests."
    
    # Staff / Human assistance
    if 'human' in message or 'staff' in message or 'employee' in message or 'manager' in message or 'help' in message:
        return "I've notified our staff that you need assistance. One of our team members will get back to you shortly through this chat!"
    
    # Pricing
    if 'price' in message or 'cost' in message or 'how much' in message:
        return "Our room prices start from ₹2500 for Single rooms. Please check the 'Rooms' section for detailed pricing and availability."

    # Default response
    responses = [
        "That's an interesting question! For specific details, I recommend checking our 'Rooms' or 'Dining' sections, or I can connect you with our staff.",
        "I'm here to help! Could you please clarify your request? You can ask about check-in times, room types, or our dining menu.",
        "Hotel Luxe aims for excellence! How else can I assist you with your booking or stay?"
    ]
    return random.choice(responses)
