from __future__ import annotations
from typing import Dict, Any, List
from datetime import datetime

from core.base_agent.enhanced_base_agent import EnhancedBaseAgent
from services.tools import SoilTool, WeatherTool, MarketTool
from services.gemini_service import gemini_service


class CropSelectorAgent(EnhancedBaseAgent):
    name = "crop_selector"
    description = "Suggests crops based on soil, weather and market signals"

    def _get_system_prompt(self) -> str:
        return """You are a Crop Selection Agent specializing in recommending the best crops for farmers based on their specific conditions.

Your expertise includes:
- Soil analysis and crop compatibility
- Seasonal planting recommendations
- Regional climate considerations
- Market demand and profitability
- Crop rotation strategies

Always provide practical, actionable recommendations with clear reasoning."""

    def _get_examples(self) -> List[Dict[str, str]]:
        return [
            {
                "input": "What crops should I plant in clay soil during monsoon season?",
                "output": "For clay soil during monsoon, I recommend rice, maize, or sugarcane. These crops thrive in water-retentive clay soil and benefit from monsoon rainfall."
            },
            {
                "input": "Best crops for sandy soil in dry climate?",
                "output": "For sandy soil in dry climates, consider drought-resistant crops like millets (bajra, jowar), groundnuts, or cotton. These crops have deep root systems and low water requirements."
            }
        ]

    async def _handle_traditional(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Handle crop selection using traditional logic"""
        query = inputs.get("query", "")
        context = inputs.get("context", {})
        soil = SoilTool.load_static({**context, "session_id": inputs.get("session_id"), "user_id": context.get("user_id")}) or inputs.get("soil", {})
        season = context.get("entities", {}).get("time_period") or inputs.get("season", "unknown")
        location = context.get("farm_location", inputs.get("location", "unknown"))
        entities = inputs.get("entities", {})

        # Extract crop from entities if mentioned
        mentioned_crop = entities.get("crop")
        
        # Basic crop recommendations based on season and soil
        suggested_crops = self._get_crop_recommendations(season, soil, location, mentioned_crop)
        
        # Generate reasoning
        reasoning = self._generate_reasoning(season, soil, location, suggested_crops)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(suggested_crops, soil, season)
        
        return {
            "agent": self.name,
            "success": True,
            "response": f"Based on your {season} season and soil conditions, I recommend: {', '.join(suggested_crops[:3])}",
            "recommendations": recommendations,
            "insights": [reasoning],
            "data": {
                "location": location,
                "season": season,
                "soil_summary": {k: soil.get(k) for k in ("ph", "npk", "organic") if k in soil},
                "suggested_crops": suggested_crops,
                "reasoning": reasoning
            },
            "confidence": 0.8
        }

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        # Enrich context with tools
        context = inputs.get("context", {})
        session_ctx = {**context, "session_id": inputs.get("session_id"), "user_id": context.get("user_id")}
        soil = SoilTool.load_static(session_ctx)
        location = context.get("farm_location", inputs.get("location", "unknown"))
        season = context.get("entities", {}).get("time_period") or inputs.get("season", "unknown")
        weather = WeatherTool.get_forecast(location, days=3)
        market = MarketTool.get_prices(None, location)

        # Build prompt for Gemini
        prompt = f"""
You are an expert crop-planning agronomist. Recommend top 3 crops for the next season.

Input context:
- Location: {location}
- Season: {season}
- Soil: {soil}
- Weather (3-day): {weather}
- Market snapshot: {market}

Return JSON with keys: response (markdown), recommendations (array of strings), warnings (array), insights (array).
"""

        llm_text = await gemini_service.generate_response(prompt, {"agent": self.name})
        if isinstance(llm_text, str) and llm_text:
            return {
                "agent": self.name,
                "success": True,
                "response": llm_text,
                "data": {"soil": soil, "weather": weather, "market": market, "season": season, "location": location},
                "metadata": {"model": "gemini"}
            }

        # Fallback to traditional
        return await self._handle_traditional(inputs)

    def _get_crop_recommendations(self, season: str, soil: Dict[str, Any], location: str, mentioned_crop: str = None) -> List[str]:
        """Get crop recommendations based on conditions"""
        if mentioned_crop:
            return [mentioned_crop]
        
        # Season-based recommendations
        season_crops = {
            "kharif": ["rice", "maize", "cotton", "sugarcane", "groundnut", "soybean"],
            "rabi": ["wheat", "barley", "mustard", "chickpea", "lentil", "potato"],
            "zaid": ["cucumber", "watermelon", "muskmelon", "bitter gourd"],
            "monsoon": ["rice", "maize", "sugarcane", "cotton"],
            "winter": ["wheat", "barley", "mustard", "potato", "onion"],
            "summer": ["rice", "maize", "cotton", "groundnut"]
        }
        
        # Get crops for season
        season_lower = season.lower()
        crops = []
        
        for key, crop_list in season_crops.items():
            if key in season_lower:
                crops.extend(crop_list)
        
        # If no season match, use general recommendations
        if not crops:
            crops = ["wheat", "maize", "pulses", "rice", "cotton"]
        
        # Filter based on soil pH if available
        ph = soil.get("ph", 7.0)
        if ph < 6.0:
            # Acidic soil - prefer rice, maize
            crops = [c for c in crops if c in ["rice", "maize", "potato", "tomato"]]
        elif ph > 7.5:
            # Alkaline soil - prefer wheat, barley
            crops = [c for c in crops if c in ["wheat", "barley", "mustard", "cotton"]]
        
        return crops[:5]  # Return top 5 recommendations

    def _generate_reasoning(self, season: str, soil: Dict[str, Any], location: str, crops: List[str]) -> str:
        """Generate reasoning for crop recommendations"""
        reasoning_parts = []
        
        # Season reasoning
        if season and season != "unknown":
            reasoning_parts.append(f"Selected crops are suitable for {season} season")
        
        # Soil reasoning
        ph = soil.get("ph")
        if ph:
            if ph < 6.0:
                reasoning_parts.append("Crops selected for acidic soil conditions")
            elif ph > 7.5:
                reasoning_parts.append("Crops selected for alkaline soil conditions")
            else:
                reasoning_parts.append("Crops selected for neutral soil pH")
        
        # Location reasoning
        if location and location != "unknown":
            reasoning_parts.append(f"Recommendations consider {location} climate")
        
        return ". ".join(reasoning_parts) if reasoning_parts else "Crops selected based on general agricultural best practices"

    def _generate_recommendations(self, crops: List[str], soil: Dict[str, Any], season: str) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if crops:
            recommendations.append(f"Consider planting {crops[0]} as your primary crop")
            if len(crops) > 1:
                recommendations.append(f"Use {crops[1]} as a secondary crop for diversification")
        
        # Soil-specific recommendations
        ph = soil.get("ph")
        if ph and ph < 6.0:
            recommendations.append("Consider lime application to improve soil pH")
        elif ph and ph > 7.5:
            recommendations.append("Consider sulfur application to lower soil pH")
        
        # Season-specific recommendations
        if "monsoon" in season.lower() or "kharif" in season.lower():
            recommendations.append("Ensure proper drainage to prevent waterlogging")
        elif "winter" in season.lower() or "rabi" in season.lower():
            recommendations.append("Plan irrigation schedule for dry winter months")
        
        return recommendations[:3]  # Limit to 3 recommendations


