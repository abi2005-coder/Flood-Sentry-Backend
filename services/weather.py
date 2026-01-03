from datetime import datetime
import random

def get_rainfall(city: str = "Delhi"):
    rain_intensity = round(random.uniform(10, 60), 2)

    return {
        "city": city,
        "rain_intensity_mm_hr": rain_intensity,
        "source": "Mock-Weather-API",
        "timestamp": datetime.utcnow().isoformat()
    }
