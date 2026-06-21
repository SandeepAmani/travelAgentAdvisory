# Travel Booking Agent

A Python-based travel booking assistant using the Groq API and simulated travel data.

## Features

- Search flights, trains, and hotels across popular Indian routes
- Check availability before booking
- Book flights, trains, and hotels with simulated PNRs
- Cancel bookings and show refund details
- Check booking status by PNR

## Setup

1. Create a `.env` file in the project folder:

```
GROQ_API_KEY=your_groq_api_key_here
```

2. Install dependencies:

```powershell
python -m pip install groq python-dotenv
```

## Run

```powershell
python travel_agent.py
```

The script includes built-in test prompts for:

- Searching flights from Delhi to Mumbai
- Booking a cheap flight from Delhi to Mumbai
- Finding trains from Delhi to Jaipur
- Searching hotels in Goa
- Planning a Delhi→Goa trip with a budget hotel
- Cancelling a sample booking

## Notes

- All travel data is simulated and realistic for demonstration only.
- The agent uses OpenAI-compatible function calling with a Groq tools schema.
- Prices are displayed in Indian Rupees (₹).
