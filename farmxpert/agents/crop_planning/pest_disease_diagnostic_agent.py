from __future__ import annotations
from typing import Dict, Any, List

from core.base_agent.base_agent import BaseAgent


class PestDiseaseDiagnosticAgent(BaseAgent):
    name = "pest_disease_diagnostic_agent"
    description = "Understands pest/disease symptoms described by the farmer and recommends appropriate treatments"

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        symptoms = inputs.get("symptoms", [])
        crop = inputs.get("crop", "unknown")
        location = inputs.get("location", "unknown")
        weather_conditions = inputs.get("weather_conditions", {})
        
        # Stub diagnosis based on common symptoms
        possible_issues = []
        treatments = []
        
        if "yellowing leaves" in symptoms:
            possible_issues.append("Nitrogen deficiency or aphid infestation")
            treatments.append("Apply nitrogen fertilizer or neem oil spray")
            
        if "brown spots" in symptoms:
            possible_issues.append("Fungal disease (blight)")
            treatments.append("Apply copper-based fungicide")
            
        if "wilting" in symptoms:
            possible_issues.append("Root rot or water stress")
            treatments.append("Improve drainage and reduce watering")
            
        if not possible_issues:
            possible_issues.append("No clear diagnosis from symptoms")
            treatments.append("Contact local agricultural extension officer")
            
        return {
            "agent": self.name,
            "crop": crop,
            "symptoms_analyzed": symptoms,
            "possible_issues": possible_issues,
            "recommended_treatments": treatments,
            "severity_level": "moderate",
            "follow_up_required": True
        }
