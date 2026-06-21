import json
import os
import random
from datetime import datetime, timedelta

from dotenv import load_dotenv
from groq import AuthenticationError, Client

# Load the API key from .env file
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise EnvironmentError("GROQ_API_KEY not found in .env")

client = Client(api_key=GROQ_API_KEY)
MODEL = "llama-3.3-70b-versatile"

# -----------------------------------------------------------------------------
# Simulated travel search / booking tools
# -----------------------------------------------------------------------------

def search_flights(origin, destination, date):
    """Simulate flight search results for common Indian routes."""
    origin = origin.strip().title()
    destination = destination.strip().title()
    flights = []

    if origin == "Delhi" and destination == "Mumbai":
        flights = [
            {
                "flight_number": "AI-101",
                "airline": "Air India",
                "departure": "06:00",
                "arrival": "08:15",
                "price": 3500,
                "duration": "2h 15m",
            },
            {
                "flight_number": "6E-202",
                "airline": "IndiGo",
                "departure": "14:30",
                "arrival": "16:45",
                "price": 2800,
                "duration": "2h 15m",
            },
            {
                "flight_number": "SG-305",
                "airline": "SpiceJet",
                "departure": "09:00",
                "arrival": "11:15",
                "price": 3100,
                "duration": "2h 15m",
            },
            {
                "flight_number": "UK-888",
                "airline": "Vistara",
                "departure": "20:00",
                "arrival": "22:15",
                "price": 4200,
                "duration": "2h 15m",
            },
        ]
    elif origin == "Mumbai" and destination == "Delhi":
        flights = [
            {
                "flight_number": "AI-102",
                "airline": "Air India",
                "departure": "07:00",
                "arrival": "09:15",
                "price": 3600,
                "duration": "2h 15m",
            },
            {
                "flight_number": "6E-203",
                "airline": "IndiGo",
                "departure": "15:00",
                "arrival": "17:15",
                "price": 2900,
                "duration": "2h 15m",
            },
        ]
    elif origin == "Delhi" and destination == "Goa":
        flights = [
            {
                "flight_number": "6E-501",
                "airline": "IndiGo",
                "departure": "08:00",
                "arrival": "10:30",
                "price": 4500,
                "duration": "2h 30m",
            },
            {
                "flight_number": "SG-601",
                "airline": "SpiceJet",
                "departure": "13:00",
                "arrival": "15:30",
                "price": 3800,
                "duration": "2h 30m",
            },
        ]
    elif origin == "Bangalore" and destination == "Delhi":
        flights = [
            {
                "flight_number": "AI-501",
                "airline": "Air India",
                "departure": "06:30",
                "arrival": "09:00",
                "price": 4800,
                "duration": "3h 30m",
            },
            {
                "flight_number": "6E-701",
                "airline": "IndiGo",
                "departure": "11:00",
                "arrival": "13:30",
                "price": 3200,
                "duration": "3h 30m",
            },
        ]

    return json.dumps({"results": flights}, ensure_ascii=False)


def search_trains(origin, destination, date):
    """Simulate train search results for common Indian rail routes."""
    origin = origin.strip().title()
    destination = destination.strip().title()
    trains = []

    if origin == "Delhi" and destination == "Mumbai":
        trains = [
            {
                "train_number": "12951",
                "name": "Rajdhani Express",
                "departure": "16:25",
                "arrival": "08:15+1",
                "classes": {"3AC": 1850, "2AC": 2800},
            },
            {
                "train_number": "12137",
                "name": "Mumbai Express",
                "departure": "23:25",
                "arrival": "16:00+1",
                "classes": {"SL": 750, "3AC": 1200},
            },
        ]
    elif origin == "Delhi" and destination == "Jaipur":
        trains = [
            {
                "train_number": "12015",
                "name": "Shatabdi Express",
                "departure": "06:05",
                "arrival": "10:30",
                "classes": {"CC": 780},
            },
            {
                "train_number": "12985",
                "name": "Ajmer Shatabdi",
                "departure": "15:50",
                "arrival": "20:40",
                "classes": {"CC": 680},
            },
        ]

    return json.dumps({"results": trains}, ensure_ascii=False)


def search_hotels(city, checkin_date, checkout_date, guests):
    """Simulate hotel search results for select Indian cities."""
    city = city.strip().title()
    hotels = []

    if city == "Mumbai":
        hotels = [
            {
                "hotel_name": "Taj Mahal Palace",
                "rating": "5-star",
                "price_per_night": 12000,
                "amenities": ["Free breakfast", "Pool", "Sea view", "Spa"],
            },
            {
                "hotel_name": "Hotel Marine Plaza",
                "rating": "4-star",
                "price_per_night": 5500,
                "amenities": ["Gym", "Breakfast", "City view"],
            },
            {
                "hotel_name": "Treebo Trend",
                "rating": "3-star",
                "price_per_night": 2200,
                "amenities": ["Free wifi", "Breakfast", "Airport transfer"],
            },
            {
                "hotel_name": "OYO Rooms",
                "rating": "Budget",
                "price_per_night": 1100,
                "amenities": ["AC", "Wifi", "24/7 support"],
            },
        ]
    elif city == "Goa":
        hotels = [
            {
                "hotel_name": "Taj Exotica",
                "rating": "5-star",
                "price_per_night": 15000,
                "amenities": ["Beach access", "Pool", "Fine dining"],
            },
            {
                "hotel_name": "Novotel Goa",
                "rating": "4-star",
                "price_per_night": 6500,
                "amenities": ["Pool", "Gym", "Spa"],
            },
            {
                "hotel_name": "FabHotel",
                "rating": "3-star",
                "price_per_night": 1800,
                "amenities": ["Wifi", "Breakfast", "Clean rooms"],
            },
        ]
    elif city == "Jaipur":
        hotels = [
            {
                "hotel_name": "Rambagh Palace",
                "rating": "5-star",
                "price_per_night": 20000,
                "amenities": ["Palace heritage", "Pool", "Luxury dining"],
            },
            {
                "hotel_name": "Holiday Inn",
                "rating": "4-star",
                "price_per_night": 4500,
                "amenities": ["Pool", "Gym", "Restaurant"],
            },
            {
                "hotel_name": "Hotel Pearl Palace",
                "rating": "Budget",
                "price_per_night": 1500,
                "amenities": ["Free wifi", "Parking", "Breakfast"],
            },
        ]

    return json.dumps(
        {
            "results": hotels,
            "checkin_date": checkin_date,
            "checkout_date": checkout_date,
            "guests": guests,
        },
        ensure_ascii=False,
    )


def check_availability(type, identifier, date, passengers):
    """Simulate availability for flights, trains, and hotels."""
    identifier = identifier.strip().upper()
    result = {"available": True}

    if type == "flight":
        if identifier == "AI-101":
            result["seats_left"] = 3
        else:
            result["seats_left"] = 12
    elif type == "train":
        if identifier == "12951":
            result["waitlist_position"] = 1
            result["available"] = False
        else:
            result["seats_left"] = 20
    elif type == "hotel":
        if identifier.lower() == "taj mahal palace":
            result["rooms_left"] = 2
        else:
            result["rooms_left"] = 5

    return json.dumps(result, ensure_ascii=False)


def parse_nights(date_string):
    """Parse a hotel stay duration from a date string."""
    if "to" in date_string:
        parts = [part.strip() for part in date_string.split("to")]
        try:
            checkin = datetime.strptime(parts[0], "%Y-%m-%d")
            checkout = datetime.strptime(parts[1], "%Y-%m-%d")
            nights = max(1, (checkout - checkin).days)
            return nights
        except ValueError:
            return 1
    return 1


def book_ticket(type, identifier, date, passengers, passenger_name, class_type):
    """Simulate booking a flight, train, or hotel ticket."""
    identifier = identifier.strip().upper()
    passenger_name = passenger_name.strip() if passenger_name else "Guest"
    pnr = f"PNR-{random.randint(100000, 999999)}"

    # Determine price from the simulated inventory
    flight_data = json.loads(search_flights("Delhi", "Mumbai", date))
    train_data = json.loads(search_trains("Delhi", "Mumbai", date))
    hotel_data = json.loads(search_hotels("Mumbai", date, date, passengers))

    price = 0
    details = {}

    if type == "flight":
        for flight in flight_data["results"]:
            if flight["flight_number"] == identifier:
                price = flight["price"]
                details = {
                    "flight_number": identifier,
                    "airline": flight["airline"],
                    "departure": flight["departure"],
                    "arrival": flight["arrival"],
                    "class": class_type,
                }
                break
    elif type == "train":
        for train in train_data["results"]:
            if train["train_number"] == identifier:
                price = train["classes"].get(class_type, 0)
                details = {
                    "train_number": identifier,
                    "name": train["name"],
                    "departure": train["departure"],
                    "arrival": train["arrival"],
                    "class": class_type,
                }
                break
    elif type == "hotel":
        hotel_name = identifier.title()
        for hotel in hotel_data["results"]:
            if hotel["hotel_name"].upper() == hotel_name.upper():
                price = hotel["price_per_night"]
                nights = parse_nights(date)
                details = {
                    "hotel_name": hotel_name,
                    "checkin_date": date.split("to")[0].strip(),
                    "nights": nights,
                    "guests": passengers,
                }
                break
        return json.dumps(
            {
                "status": "confirmed",
                "pnr": pnr,
                "details": details,
                "total_amount": price * parse_nights(date),
            },
            ensure_ascii=False,
        )

    total_amount = price * passengers
    return json.dumps(
        {
            "status": "confirmed",
            "pnr": pnr,
            "details": {
                "passenger_name": passenger_name,
                **details,
                "date": date,
            },
            "total_amount": total_amount,
        },
        ensure_ascii=False,
    )


def cancel_booking(pnr):
    """Simulate booking cancellation and refund."""
    refund_amount = random.randint(1000, 10000)
    refund_amount = int(refund_amount * 0.8)
    return json.dumps(
        {
            "status": "cancelled",
            "refund_amount": refund_amount,
            "refund_message": f"Refund of ₹{refund_amount} will be credited in 5-7 business days.",
        },
        ensure_ascii=False,
    )


def booking_status(pnr):
    """Simulate booking status lookup by PNR."""
    if not pnr.startswith("PNR-"):
        return json.dumps(
            {"status": "not found", "message": "PNR not found."},
            ensure_ascii=False,
        )

    return json.dumps(
        {
            "status": "confirmed",
            "pnr": pnr,
            "details": {
                "trip": "Simulated booking details",
                "info": "Your booking is confirmed and active.",
            },
        },
        ensure_ascii=False,
    )

# -----------------------------------------------------------------------------
# Tool definitions for Groq/OpenAI-compatible function calling
# -----------------------------------------------------------------------------

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_flights",
            "description": "Search flights between two cities on a given date.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {"type": "string", "description": "Departure city."},
                    "destination": {"type": "string", "description": "Arrival city."},
                    "date": {"type": "string", "description": "Travel date in YYYY-MM-DD format."},
                },
                "required": ["origin", "destination", "date"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_trains",
            "description": "Search trains between two Indian cities on a given date.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "origin": {"type": "string"},
                    "destination": {"type": "string"},
                    "date": {"type": "string"},
                },
                "required": ["origin", "destination", "date"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_hotels",
            "description": "Search hotels in a city for a date range and number of guests.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"},
                    "checkin_date": {"type": "string"},
                    "checkout_date": {"type": "string"},
                    "guests": {"type": "integer"},
                },
                "required": ["city", "checkin_date", "checkout_date", "guests"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_availability",
            "description": "Check availability for a flight, train, or hotel.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "type": {"type": "string", "enum": ["flight", "train", "hotel"]},
                    "identifier": {"type": "string"},
                    "date": {"type": "string"},
                    "passengers": {"type": "integer"},
                },
                "required": ["type", "identifier", "date", "passengers"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "book_ticket",
            "description": "Book a flight, train, or hotel ticket with the given details.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "type": {"type": "string", "enum": ["flight", "train", "hotel"]},
                    "identifier": {"type": "string"},
                    "date": {"type": "string"},
                    "passengers": {"type": "integer"},
                    "passenger_name": {"type": "string"},
                    "class_type": {"type": "string"},
                },
                "required": ["type", "identifier", "date", "passengers", "passenger_name", "class_type"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_booking",
            "description": "Cancel a booking using the PNR and provide a refund estimate.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "pnr": {"type": "string", "description": "The booking PNR number, e.g. PNR-123456."},
                },
                "required": ["pnr"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "booking_status",
            "description": "Check the status of a booking using the PNR.",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "pnr": {"type": "string", "description": "The booking PNR number, e.g. PNR-123456."},
                },
                "required": ["pnr"],
                "additionalProperties": False,
            },
        },
    },
]

function_registry = {
    "search_flights": search_flights,
    "search_trains": search_trains,
    "search_hotels": search_hotels,
    "check_availability": check_availability,
    "book_ticket": book_ticket,
    "cancel_booking": cancel_booking,
    "booking_status": booking_status,
}

SYSTEM_PROMPT = (
    "You are a helpful travel booking assistant, similar to MakeMyTrip.\n"
    "You help users search and book flights, trains, and hotels across India.\n"
    "Rules:\n"
    "- Always search before recommending options\n"
    "- Show prices clearly in ₹ (Indian Rupees)\n"
    "- Check availability before booking\n"
    "- Ask for passenger name if not provided\n"
    "- Confirm all details before making a booking\n"
    "- For multi-city trips, handle each leg separately"
    "- Be friendly and conversational"
)


def extract_message_text(response):
    """Extract plain text from the Groq response object."""
    if hasattr(response, "output_text") and response.output_text is not None:
        return response.output_text

    if hasattr(response, "to_dict"):
        response = response.to_dict()

    if isinstance(response, dict):
        if "output_text" in response and response["output_text"] is not None:
            return response["output_text"]

        if "choices" in response and isinstance(response["choices"], list):
            for choice in response["choices"]:
                if isinstance(choice, dict):
                    message = choice.get("message")
                    if isinstance(message, dict):
                        content = message.get("content")
                        if isinstance(content, str):
                            return content
                        if isinstance(content, list):
                            parts = []
                            for item in content:
                                if isinstance(item, dict) and "text" in item:
                                    parts.append(item["text"])
                            if parts:
                                return "".join(parts)
                        if "text" in message and isinstance(message["text"], str):
                            return message["text"]
                    if "text" in choice and isinstance(choice["text"], str):
                        return choice["text"]
        if "output" in response and isinstance(response["output"], list):
            for part in response["output"]:
                if isinstance(part, dict) and part.get("type") == "message":
                    if "text" in part:
                        return part["text"]
    return ""


def _parse_xml_tool_call(text):
    """
    Fallback parser for malformed XML-style tool calls that some Groq models emit.
    Handles both formats the model produces:
      <function=NAME({"key": "val"})</function>
      <function=NAME {"key": "val"}</function>
    """
    import re
    if not text or "<function=" not in text:
        return None
    # Match: <function=NAME(JSON)</function> or <function=NAME JSON</function>
    pattern = r"<function=(\w+)\s*[\(]?\s*(\{.*?\})\s*[\)]?\s*(?:</function>)?"
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        return None
    name = match.group(1)
    try:
        arguments = json.loads(match.group(2))
    except json.JSONDecodeError:
        return None
    return {
        "id": "fallback-xml-call",
        "function": {"name": name, "arguments": arguments},
    }


def extract_tool_call(response):
    """Extract a tool call from the Groq response, if present."""
    if hasattr(response, "to_dict"):
        response = response.to_dict()

    if isinstance(response, dict):
        if "choices" in response and isinstance(response["choices"], list):
            for choice in response["choices"]:
                if isinstance(choice, dict):
                    message = choice.get("message") or {}
                    if isinstance(message, dict):
                        if "tool_calls" in message and isinstance(message["tool_calls"], list) and message["tool_calls"]:
                            return message["tool_calls"][0]
                        if "function_call" in message and message["function_call"]:
                            return message["function_call"]
                        tool_call = message.get("tool_call")
                        if tool_call:
                            return tool_call
                        # Fallback: model emitted XML-style call inside content text
                        content = message.get("content") or ""
                        if isinstance(content, str):
                            xml_call = _parse_xml_tool_call(content)
                            if xml_call:
                                print("⚠️  XML-style tool call detected — parsing as fallback.")
                                return xml_call
                    tool_call = choice.get("tool_call")
                    if tool_call:
                        return tool_call

        if "tool_calls" in response:
            calls = response["tool_calls"]
            if calls:
                return calls[0]

        if "output" in response and isinstance(response["output"], list):
            for part in response["output"]:
                if isinstance(part, dict) and part.get("type") == "tool_call":
                    return part
                if isinstance(part, dict) and part.get("role") == "tool":
                    return part

    return None


def normalize_arguments(arguments):
    """Convert tool call arguments into a Python dict."""
    if isinstance(arguments, dict):
        return arguments
    if isinstance(arguments, str):
        try:
            return json.loads(arguments)
        except json.JSONDecodeError:
            return {}
    return {}


def run_agent(user_message):
    """Run the Groq agent loop for user input and tool execution."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]

    for loop_count in range(1, 11):
        print(f"\n🤖 Agent iteration {loop_count}")
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=tools,
                tool_choice="auto",
            )
        except AuthenticationError as exc:
            print("⚠️ Authentication failed: please check GROQ_API_KEY in .env.")
            print(exc)
            return None
        except Exception as exc:
            print("⚠️ Groq API request failed:", exc)
            return None

        tool_call = extract_tool_call(response)
        agent_text = extract_message_text(response)

        if tool_call:
            tool_name = (
                tool_call.get("tool")
                or tool_call.get("name")
                or (tool_call.get("function") or {}).get("name")
            )
            arguments = normalize_arguments(
                tool_call.get("arguments")
                or (tool_call.get("function") or {}).get("arguments", {})
            )
            print(f"🔧 Tool Call: {tool_name}")
            print(f"🔎 Reason: The agent is invoking a tool to fulfill the request.")
            print(f"   Parameters: {json.dumps(arguments, ensure_ascii=False)}")

            if tool_name not in function_registry:
                print(f"⚠️ Tool '{tool_name}' is not available in function_registry.")
                break

            tool_result = function_registry[tool_name](**arguments)
            print(f"📋 Result from {tool_name}: {tool_result}")

            tool_call_id = tool_call.get("id") or "fallback-xml-call"
            is_fallback = tool_call_id == "fallback-xml-call"

            if is_fallback:
                # XML fallback: synthesize a proper assistant message with tool_calls
                # so the conversation history stays valid for subsequent Groq turns.
                assistant_message = {
                    "role": "assistant",
                    "content": None,
                    "tool_calls": [
                        {
                            "id": tool_call_id,
                            "type": "function",
                            "function": {
                                "name": tool_name,
                                "arguments": json.dumps(arguments),
                            },
                        }
                    ],
                }
            else:
                raw_response = response.to_dict() if hasattr(response, "to_dict") else response
                assistant_message = (
                    raw_response.get("choices", [{}])[0].get("message", {})
                    if isinstance(raw_response, dict)
                    else {"role": "assistant", "content": agent_text}
                )
            messages.append(assistant_message)
            tool_message = {
                "role": "tool",
                "tool_call_id": tool_call_id,
                "content": tool_result,
            }
            messages.append(tool_message)
            continue

        print(f"🤖 Agent: {agent_text}")
        return agent_text

    print("⚠️ Reached maximum agent loop limit without a final response.")
    return None


if __name__ == "__main__":
    tests = [
        "Search flights from Delhi to Mumbai on 2026-06-25",
        "Book the cheapest flight from Delhi to Mumbai on June 25 for 2 passengers. Name: Amit Kumar",
        "Find trains from Delhi to Jaipur tomorrow",
        "Search hotels in Goa for June 28 to July 1 for 2 guests",
        "I want to plan a trip: fly Delhi to Goa on June 28, stay 3 nights at a budget hotel, book everything. Name: Pavan",
        "Cancel my booking PNR-123456",
    ]

    separator = "\n" + "=" * 80 + "\n"
    for test in tests:
        print(separator)
        print(f"🧑 User: {test}")
        result = run_agent(test)
        if result:
            print(f"\n✅ Final response:\n{result}")
        else:
            print("❌ The agent did not return a final response.")
