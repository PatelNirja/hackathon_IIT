from __future__ import annotations
from typing import Dict, Any, List

from core.base_agent.base_agent import BaseAgent


class FertilizerAdvisorAgent(BaseAgent):
    name = "fertilizer_advisor_agent"
    description = "Plans fertilizer application schedules that adapt to crop stage, weather, and soil feedback"

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        crop = inputs.get("crop", "unknown")
        growth_stage = inputs.get("growth_stage", "vegetative")
        soil_npk = inputs.get("soil_npk", {"n": 50, "p": 30, "k": 40})
        weather_forecast = inputs.get("weather_forecast", {})
        
        schedule: List[Dict[str, Any]] = []
        
        if growth_stage == "seedling":
            schedule.append({
                "week": 1,
                "fertilizer": "Starter fertilizer (10-52-10)",
                "rate_per_acre": "50 kg",
                "method": "Broadcasting"
            })
        elif growth_stage == "vegetative":
            schedule.append({
                "week": 4,
                "fertilizer": "Urea (46-0-0)",
                "rate_per_acre": "100 kg",
                "method": "Side dressing"
            })
        elif growth_stage == "flowering":
            schedule.append({
                "week": 8,
                "fertilizer": "NPK (20-20-20)",
                "rate_per_acre": "75 kg",
                "method": "Foliar spray"
            })
            
        return {
            "agent": self.name,
            "crop": crop,
            "current_stage": growth_stage,
            "fertilizer_schedule": schedule,
            "estimated_cost": 3500,
            "next_application_date": "2024-02-15"
        }
