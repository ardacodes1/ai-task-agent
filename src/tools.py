def calendar_check(date_range):
    return f"Available slots for {date_range}: Monday 6pm, Wednesday 5:30pm"


def search_service(query):
    return [
        {"name": "Workspace A", "price": "$15/day", "location": "Warsaw"},
        {"name": "Workspace B", "price": "$18/day", "location": "Warsaw"},
        {"name": "Workspace C", "price": "$20/day", "location": "Warsaw"},
    ]


def booking_service(option):
    return f"Booking confirmed for {option}"


def reminder_create(details):
    return f"Reminder created: {details}"