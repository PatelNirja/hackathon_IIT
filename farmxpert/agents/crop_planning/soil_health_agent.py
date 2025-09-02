from __future__ import annotations
from typing import Dict, Any, List

import json
import os
from core.base_agent.enhanced_base_agent import EnhancedBaseAgent
from config.settings import settings
from services.gemini_service import gemini_service
from repositories.farm_repository import FarmRepository
from sqlalchemy.orm import Session


class SoilHealthAgent(EnhancedBaseAgent):
    name = "soil_health"
    description = "Analyzes soil data and provides recommendations for soil improvement and crop suitability"

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        context = inputs.get("context", {})
        session_id = inputs.get("session_id")
        soil_data = context.get("farm_data", {}).get("soil", {})

        # Optional static JSON fallback: {static_data_dir}/soil/{session_id}.json or {user_id}.json
        if not soil_data:
            static_dir = os.path.join(settings.static_data_dir, "soil")
            candidates = []
            if session_id:
                candidates.append(os.path.join(static_dir, f"{session_id}.json"))
            user_id = context.get("user_id")
            if user_id:
                candidates.append(os.path.join(static_dir, f"{user_id}.json"))
            for path in candidates:
                try:
                    if os.path.exists(path):
                        with open(path, "r", encoding="utf-8") as f:
                            payload = json.load(f)
                            soil_data = (payload.get("soil_data") or payload.get("soil") or {})
                            if soil_data:
                                break
                except Exception:
                    pass

        insights: List[str] = []
        recommendations: List[str] = []
        warnings: List[str] = []

        ph = soil_data.get("ph")
        if ph is not None:
            if ph < 6.0:
                insights.append("Soil is acidic")
                recommendations.append("Apply agricultural lime to raise pH towards 6.5–7.0")
            elif ph > 7.5:
                insights.append("Soil is alkaline")
                recommendations.append("Apply elemental sulfur/acidifying amendments to lower pH towards neutral")
            else:
                insights.append("Soil pH is near optimal for most field crops")

        npk = soil_data.get("npk") or {}
        if isinstance(npk, dict):
            if npk.get("nitrogen", 0) < 0.3:
                recommendations.append("Increase nitrogen via split urea applications or organic manures")
            if npk.get("phosphorus", 0) < 0.3:
                recommendations.append("Incorporate phosphorus sources (DAP/SSP) based on soil test rate")
            if npk.get("potassium", 0) < 0.3:
                recommendations.append("Apply muriate of potash where K is low")

        organic = soil_data.get("organic_content") or soil_data.get("organic_matter")
        if organic is not None and organic < 2.0:
            recommendations.append("Add compost/FYM and consider cover crops to lift organic matter >2%")

        moisture = soil_data.get("moisture")
        if moisture is not None and moisture < 15:
            warnings.append("Low soil moisture; plan irrigation or mulch to conserve water")

        return {
            "agent": self.name,
            "success": True,
            "response": {
                "summary": "Soil health assessment completed",
                "insights": insights,
                "recommendations": recommendations,
                "warnings": warnings
            },
            "data": {"soil": soil_data},
            "metadata": {"source": "static_or_session"}
        }
    
    def _generate_long_term_recommendations(self, soil_data: Dict[str, Any], trend_data: List[Dict[str, Any]]) -> List[str]:
        """Generate long-term soil improvement recommendations"""
        recommendations = []
        
        # Analyze pH trends
        if soil_data.get('ph', 0) < 6.0:
            recommendations.append("Consider lime application to raise soil pH")
        elif soil_data.get('ph', 0) > 7.5:
            recommendations.append("Consider sulfur application to lower soil pH")
        
        # Analyze organic matter
        if soil_data.get('organic_matter', 0) < 2.0:
            recommendations.append("Increase organic matter through cover crops and compost")
        
        # Analyze nutrient trends
        if trend_data and len(trend_data) > 1:
            recent = trend_data[0]
            older = trend_data[-1]
            
            if recent.get('nitrogen', 0) < older.get('nitrogen', 0):
                recommendations.append("Nitrogen levels declining - review fertilization strategy")
            
            if recent.get('phosphorus', 0) < older.get('phosphorus', 0):
                recommendations.append("Phosphorus levels declining - consider phosphate application")
        
        return recommendations
    
    def _generate_crop_specific_advice(self, soil_data: Dict[str, Any], current_crops: List[str]) -> Dict[str, List[str]]:
        """Generate crop-specific soil advice"""
        crop_advice = {}
        
        for crop in current_crops:
            advice = []
            
            # pH requirements
            ph = soil_data.get('ph', 0)
            if crop.lower() in ['corn', 'wheat', 'soybeans'] and ph < 6.0:
                advice.append(f"{crop} prefers slightly acidic soil - current pH may be too low")
            elif crop.lower() in ['alfalfa', 'clover'] and ph < 6.5:
                advice.append(f"{crop} requires neutral to alkaline soil - current pH may be too low")
            
            # Nitrogen requirements
            nitrogen = soil_data.get('nitrogen', 0)
            if crop.lower() in ['corn', 'wheat'] and nitrogen < 20:
                advice.append(f"{crop} is a heavy nitrogen feeder - consider additional nitrogen application")
            
            # Phosphorus requirements
            phosphorus = soil_data.get('phosphorus', 0)
            if crop.lower() in ['corn', 'soybeans'] and phosphorus < 15:
                advice.append(f"{crop} benefits from adequate phosphorus - consider phosphate application")
            
            if advice:
                crop_advice[crop] = advice
        
        return crop_advice
