from fastapi import FastAPI
from services.weather import get_rainfall
from services.gravity_engine import predict_flood_risk
from services.vision_mock import verify_flood_from_cctv
from services.sms_mock import receive_sos_sms



app = FastAPI(
    title="Flood-Sentry Backend",
    description="Prediction-based urban flood monitoring system",
    version="1.0"
)

@app.get("/")
def root():
    return {"status": "Flood-Sentry backend running"}

@app.get("/health")
def health():
    return {"backend": "UP", "message": "All systems nominal"}

@app.get("/weather/rainfall")
def rainfall(city: str = "Delhi"):
    return get_rainfall(city)

@app.post("/predict-flood")
def predict_flood(data: dict):
    return predict_flood_risk(
        ward_id=data.get("ward_id"),
        rain_intensity=data.get("rain_intensity"),
        elevation_mean=data.get("elevation_mean"),
        elevation_variance=data.get("elevation_variance"),
    )

@app.post("/verify-cctv")
def verify_cctv(data: dict):
    camera_id = data.get("camera_id", "UNKNOWN_CAM")
    return verify_flood_from_cctv(camera_id)

@app.post("/sms/sos")
def sms_sos(data: dict):
    return receive_sos_sms(
        phone=data.get("phone"),
        lat=data.get("lat"),
        lon=data.get("lon"),
        message=data.get("message")
    )


