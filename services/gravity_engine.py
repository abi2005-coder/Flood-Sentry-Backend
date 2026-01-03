def predict_flood_risk(
    ward_id: str,
    rain_intensity: float,
    elevation_mean: float,
    elevation_variance: float
):
    """
    Physics-inspired gravity model for flood risk prediction
    """

    # Avoid division by zero
    if elevation_variance <= 0:
        elevation_variance = 1

    # Simple risk formula (explainable)
    risk_score = rain_intensity / elevation_variance

    # Normalize risk score
    if risk_score < 0.3:
        risk_level = "GREEN"
    elif risk_score < 0.7:
        risk_level = "YELLOW"
    else:
        risk_level = "RED"

    return {
        "ward_id": ward_id,
        "rain_intensity_mm_hr": rain_intensity,
        "elevation_mean_m": elevation_mean,
        "elevation_variance": elevation_variance,
        "risk_score": round(risk_score, 2),
        "risk_level": risk_level,
        "prediction_window": "3 hours"
    }
