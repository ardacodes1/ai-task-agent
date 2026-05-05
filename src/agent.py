from src.tools import calendar_check, search_service, booking_service, reminder_create

AVAILABLE_SLOTS = ["Monday 6pm", "Wednesday 5:30pm"]


def has_budget_info(text):
    return (
        "under" in text
        or "budget" in text
        or "$" in text
        or "€" in text
        or any(char.isdigit() for char in text)
    )


def has_time_info(text):
    return (
        "next week" in text
        or "tomorrow" in text
        or "today" in text
        or "next" in text
        or "pm" in text
        or "am" in text
        or any(char.isdigit() for char in text)
    )


def run_agent(user_request):
    request = user_request.lower().strip()

    if not request:
        return {
            "status": "failed",
            "intent": "unknown",
            "steps": [],
            "result": None,
            "blockers": ["User request is empty."],
            "clarifying_question": "Please enter a task."
        }

    steps = []

    # -------- BOOKING CONFIRMATION --------
    for slot in AVAILABLE_SLOTS:
        if slot.lower() in request:
            steps.append("Identified selected appointment slot")
            steps.append("Used booking_service to confirm the selected option")
            steps.append("Used reminder_create to create a reminder")

            booking = booking_service(slot)
            reminder = reminder_create(f"Appointment booked for {slot}")

            return {
                "status": "success",
                "intent": "confirm_booking",
                "steps": steps,
                "result": [booking, reminder],
                "blockers": []
            }

    # -------- TRIP PLANNING --------
    if "trip" in request or "travel" in request:
        steps.append("Identified intent: trip planning")

        if "day" not in request and not any(char.isdigit() for char in request):
            return {
                "status": "needs_clarification",
                "intent": "plan_trip",
                "steps": steps,
                "result": None,
                "blockers": ["Trip duration missing"],
                "clarifying_question": "How many days is your trip?"
            }

        if not has_budget_info(request):
            return {
                "status": "needs_clarification",
                "intent": "plan_trip",
                "steps": steps,
                "result": None,
                "blockers": ["Budget missing"],
                "clarifying_question": "What is your budget?"
            }

        steps.append("Generated simple trip plan")

        return {
            "status": "success",
            "intent": "plan_trip",
            "steps": steps,
            "result": [
                "Day 1: City center tour + local food",
                "Day 2: Museum + park visit"
            ],
            "blockers": []
        }

    # -------- MEETING WITH PERSON --------
    if "meeting" in request:
        steps.append("Identified intent: schedule meeting")

        if "with" not in request:
            return {
                "status": "needs_clarification",
                "intent": "schedule_meeting",
                "steps": steps,
                "result": None,
                "blockers": ["Missing person name"],
                "clarifying_question": "Who is the meeting with?"
            }

        if not has_time_info(request):
            return {
                "status": "needs_clarification",
                "intent": "schedule_meeting",
                "steps": steps,
                "result": None,
                "blockers": ["Missing date or time"],
                "clarifying_question": "When should I schedule the meeting?"
            }

        steps.append("Used calendar_check to find available times")
        availability = calendar_check("next available slot")

        return {
            "status": "needs_clarification",
            "intent": "choose_meeting_time",
            "steps": steps,
            "result": [availability],
            "blockers": ["User must choose a time slot"],
            "clarifying_question": "Which time do you prefer?"
        }

    # -------- COWORKING --------
    if "coworking" in request:
        steps.append("Identified intent: find coworking spaces")

        if not has_budget_info(request):
            return {
                "status": "needs_clarification",
                "intent": "find_coworking_spaces",
                "steps": steps,
                "result": None,
                "blockers": ["Missing budget"],
                "clarifying_question": "What is your budget per day?"
            }

        steps.append("Used search_service to find options")
        results = search_service(user_request)

        return {
            "status": "success",
            "intent": "find_coworking_spaces",
            "steps": steps,
            "result": results,
            "blockers": []
        }

    # -------- APPOINTMENT --------
    if (
        "appointment" in request
        or "appoinment" in request
        or "apointment" in request
        or "doctor" in request
        or "dentist" in request
    ):
        steps.append("Identified intent: schedule appointment")

        if not has_time_info(request):
            return {
                "status": "needs_clarification",
                "intent": "schedule_event",
                "steps": steps,
                "result": None,
                "blockers": ["Missing date or time"],
                "clarifying_question": "When should I check availability?"
            }

        steps.append("Used calendar_check to find available times")
        availability = calendar_check("next week after 5pm")

        return {
            "status": "needs_clarification",
            "intent": "choose_appointment_slot",
            "steps": steps,
            "result": [availability],
            "blockers": ["User must choose a slot"],
            "clarifying_question": "Which slot do you prefer?"
        }

    # -------- UNKNOWN --------
    return {
        "status": "needs_clarification",
        "intent": "unknown",
        "steps": ["Could not identify intent"],
        "result": None,
        "blockers": ["Not enough information"],
        "clarifying_question": "Can you clarify your request?"
    }