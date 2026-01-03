import random

def verify_flood_from_cctv(camera_id: str):
    """
    Mock AI Vision Engine
    Simulates tire submersion detection from CCTV
    """

    water_detected = random.choice([True, False])
    tire_submersion_ratio = round(random.uniform(0.2, 0.9), 2) if water_detected else 0.0

    status = "CRITICAL" if tire_submersion_ratio > 0.6 else "WARNING"

    return {
        "camera_id": camera_id,
        "water_detected": water_detected,
        "tire_submersion_ratio": tire_submersion_ratio,
        "status_upgrade": status,
        "method": "Mock YOLOv8 + OpenCV"
    }
