from datetime import datetime

def receive_sos_sms(phone: str, lat: float, lon: float, message: str):
    """
    Mock 2G SMS gateway
    Used when internet / CCTV is unavailable
    """

    return {
        "phone": phone,
        "location": {
            "lat": lat,
            "lon": lon
        },
        "message": message,
        "action": "SOS_PIN_ADDED",
        "received_at": datetime.utcnow().isoformat(),
        "mode": "2G_SMS"
    }
