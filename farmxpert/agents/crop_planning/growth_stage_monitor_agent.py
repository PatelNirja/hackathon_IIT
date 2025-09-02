from __future__ import annotations
from typing import Dict, Any

from core.base_agent.base_agent import BaseAgent


class GrowthStageMonitorAgent(BaseAgent):
    name = "growth_stage_monitor_agent"
    description = "Tracks the developmental stage of crops based on time and expected growth models. Adjusts other plans accordingly"

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        crop = inputs.get("crop", "unknown")
        planting_date = inputs.get("planting_date", "2024-01-01")
        current_date = inputs.get("current_date", "2024-02-01")
        environmental_factors = inputs.get("environmental_factors", {})
        
        # Calculate days since planting
        days_since_planting = 31  # Simplified calculation
        
        # Determine growth stage based on crop and days
        if crop.lower() in ["wheat", "rice", "maize"]:
            if days_since_planting < 7:
                stage = "germination"
            elif days_since_planting < 21:
                stage = "seedling"
            elif days_since_planting < 45:
                stage = "vegetative"
            elif days_since_planting < 75:
                stage = "flowering"
            elif days_since_planting < 105:
                stage = "grain_filling"
            else:
                stage = "maturity"
        else:
            stage = "vegetative"  # Default stage
            
        # Calculate expected completion percentage
        expected_days_to_maturity = 120  # Default for cereals
        completion_percentage = min((days_since_planting / expected_days_to_maturity) * 100, 100)
        
        return {
            "agent": self.name,
            "crop": crop,
            "current_stage": stage,
            "days_since_planting": days_since_planting,
            "completion_percentage": round(completion_percentage, 1),
            "expected_harvest_date": "2024-05-01",
            "next_stage_timeline": "14-21 days",
            "stage_specific_recommendations": [
                f"Monitor for {stage}-specific pests",
                f"Adjust irrigation for {stage} stage",
                f"Apply {stage}-appropriate nutrients"
            ]
        }
