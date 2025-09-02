from __future__ import annotations
from typing import Dict, Any, List, Optional
import os
import json
from datetime import datetime, timedelta

from config.settings import settings


class SoilTool:
    @staticmethod
    def load_static(context: Dict[str, Any]) -> Dict[str, Any]:
        static_dir = os.path.join(settings.static_data_dir, "soil")
        session_id = context.get("session_id")
        user_id = context.get("user_id")
        candidates: List[str] = []
        if session_id:
            candidates.append(os.path.join(static_dir, f"{session_id}.json"))
        if user_id:
            candidates.append(os.path.join(static_dir, f"{user_id}.json"))
        for path in candidates:
            try:
                if os.path.exists(path):
                    with open(path, "r", encoding="utf-8") as f:
                        payload = json.load(f)
                        soil = payload.get("soil_data") or payload.get("soil") or {}
                        return soil
            except Exception:
                continue
        # fallback to session farm_data
        return (context.get("farm_data") or {}).get("soil", {})


class WeatherTool:
    @staticmethod
    def get_forecast(location: Optional[str], days: int = 3) -> Dict[str, Any]:
        # Placeholder deterministic mock; integrate real API later
        base_temp = 26
        now = datetime.now()
        forecast = {}
        for i in range(days):
            day = now + timedelta(days=i)
            forecast[day.strftime("%Y-%m-%d")] = {
                "temp": base_temp - i,
                "humidity": 65 + i * 3,
                "precipitation": 5 + i * 7,
                "wind": 8 + i * 2,
                "condition": "rainy" if i == 2 else ("cloudy" if i == 1 else "clear")
            }
        return {"location": location or "unknown", "days": days, "forecast": forecast}


class MarketTool:
    @staticmethod
    def get_prices(crop: Optional[str], region: Optional[str]) -> Dict[str, Any]:
        # Placeholder mock; wire to mandi API later
        samples = {
            "wheat": {"avg_price": 2100, "trend": "rising"},
            "rice": {"avg_price": 2400, "trend": "stable"},
            "maize": {"avg_price": 1900, "trend": "falling"}
        }
        return {
            "crop": crop or "mixed",
            "region": region or "unknown",
            "snapshot": samples.get((crop or "").lower(), {"avg_price": 2000, "trend": "stable"})
        }


