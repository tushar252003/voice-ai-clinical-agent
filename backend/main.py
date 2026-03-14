
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from backend.tools.scheduler import check_availability, book_appointment, cancel_appointment
booking_state = {}
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def detect_language(text):
    hindi_chars = "अआइईउऊएऐओऔकखगघचछजझटठडढतथदधनपफबभमयरलवशषसह"
    if any(c in hindi_chars for c in text):
        return "hi"
    return "en"
def respond(text):
    lang = detect_language(text)
    text = text.lower()

    if "3" in text:
        result = book_appointment("patient1","cardiologist","3PM")
        if lang == "hi":
            return "आपकी अपॉइंटमेंट 3 बजे कन्फर्म हो गई है"
        return "Your appointment is confirmed at 3 PM."

    if "4" in text:
        result = book_appointment("patient1","cardiologist","4PM")
        if lang == "hi":
            return "आपकी अपॉइंटमेंट 4 बजे कन्फर्म हो गई है"
        return "Your appointment is confirmed at 4 PM."

    if "5" in text:
        result = book_appointment("patient1","cardiologist","5PM")
        if lang == "hi":
            return "आपकी अपॉइंटमेंट 5 बजे कन्फर्म हो गई है"
        return "Your appointment is confirmed at 5 PM."

    # Booking request
    if "book" in text or "बुक" in text:
        slots = check_availability("cardiologist")

        if lang == "hi":
            return f"उपलब्ध स्लॉट हैं: {', '.join(slots)}। कृपया एक चुनें।"

        return f"Available slots: {', '.join(slots)}. Choose one."

    # Cancel
    if "cancel" in text or "रद्द" in text:
        cancel_appointment("patient1")

        if lang == "hi":
            return "आपकी अपॉइंटमेंट रद्द कर दी गई है"

        return "Your appointment has been cancelled."

    # Default message
    if lang == "hi":
        return "आप 'बुक अपॉइंटमेंट' कहकर शुरू कर सकते हैं"

    return "You can say 'book appointment' to start."


@app.websocket("/chat")
async def chat(ws: WebSocket):
    await ws.accept()

    while True:
        msg = await ws.receive_text()
        response = respond(msg)
        await ws.send_text(response)
