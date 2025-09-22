from __future__ import annotations
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

from core.base_agent.enhanced_base_agent import EnhancedBaseAgent
from services.tools import SoilTool, WeatherTool, MarketTool, CropTool, WebScrapingTool, ClimatePredictionTool, MarketAnalysisTool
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
        """Handle crop selection using dynamic tools and Gemini analysis"""
        try:
            # Get tools from inputs
            tools = inputs.get("tools", {})
            context = inputs.get("context", {})
            query = inputs.get("query", "")
            
            location = context.get("farm_location", inputs.get("location", "unknown"))
            season = context.get("entities", {}).get("time_period") or inputs.get("season", "unknown")
            
            # Use dynamic tools for comprehensive analysis
            soil_data = context.get("soil_data", {})
            weather_data = {}
            market_data = {}
            crop_recommendations = {}
            
            # Get weather information using dynamic tool
            if "weather" in tools:
                try:
                    weather_data = await tools["weather"].get_weather_forecast(location, days=7)
                except Exception as e:
                    self.logger.warning(f"Failed to get weather data: {e}")
            
            # Get market information using dynamic tools
            if "market" in tools:
                try:
                    # Extract crop from query for market analysis
                    crop_mentioned = self._extract_crop_from_query(query)
                    if crop_mentioned:
                        market_data = await tools["market"].get_current_prices(crop_mentioned, location)
                    else:
                        market_data = await tools["market"].get_current_prices("wheat", location)  # Default crop
                except Exception as e:
                    self.logger.warning(f"Failed to get market data: {e}")
            
            # Get web scraping data for market trends
            web_scraping_data = {}
            if "web_scraping" in tools:
                try:
                    crop_mentioned = self._extract_crop_from_query(query)
                    if crop_mentioned:
                        web_scraping_data = await tools["web_scraping"].scrape_market_data(crop_mentioned, location)
                except Exception as e:
                    self.logger.warning(f"Failed to get web scraping data: {e}")
            
            # Get climate prediction data
            climate_data = {}
            if "climate_prediction" in tools:
                try:
                    climate_data = await tools["climate_prediction"].predict_climate_conditions(location, season, days=30)
                except Exception as e:
                    self.logger.warning(f"Failed to get climate prediction: {e}")
            
            # Get market analysis data
            market_analysis_data = {}
            if "market_analysis" in tools:
                try:
                    crop_mentioned = self._extract_crop_from_query(query)
                    if crop_mentioned:
                        market_analysis_data = await tools["market_analysis"].analyze_historical_prices(crop_mentioned, location)
                except Exception as e:
                    self.logger.warning(f"Failed to get market analysis: {e}")
            
            # Get soil analysis using dynamic tool
            if "soil" in tools and soil_data:
                try:
                    soil_analysis = await tools["soil"].analyze_soil_with_gemini(soil_data, location)
                except Exception as e:
                    self.logger.warning(f"Failed to get soil analysis: {e}")
                    soil_analysis = {"error": str(e)}
            else:
                soil_analysis = {"error": "No soil data provided"}
            
            # Get crop recommendations using dynamic tool
            if "crop" in tools:
                try:
                    crop_recommendations = await tools["crop"].get_crop_recommendations(
                        soil_data, location, season
                    )
                except Exception as e:
                    self.logger.warning(f"Failed to get crop recommendations: {e}")
                    crop_recommendations = {"error": str(e)}
            
            # Build comprehensive prompt for Gemini
            prompt = f"""
You are an expert crop-planning agronomist. Based on the following comprehensive analysis, recommend the best crops for the farmer.

Farmer's Query: "{query}"

Analysis Results:
- Location: {location}
- Season: {season}
- Soil: {soil_analysis.get('soil_type', 'Unknown')} - pH: {soil_analysis.get('ph_level', 'Unknown')}
- Weather: {weather_data.get('temperature', 'Unknown')}°C, {weather_data.get('humidity', 'Unknown')}% humidity
- Market: {market_data.get('current_prices', {})}
- Web Scraping Data: {web_scraping_data.get('current_prices', {})}
- Climate Prediction: {climate_data.get('temperature_predictions', {})}
- Market Analysis: {market_analysis_data.get('price_trends', {})}

Provide 3 crop recommendations with brief reasoning and planting timing.
"""

            response = await gemini_service.generate_response(prompt, {"agent": self.name, "task": "crop_selection"})
            
            return {
                "agent": self.name,
                "success": True,
                "response": response,
                "data": {
                    "soil_analysis": soil_analysis,
                    "weather_data": weather_data,
                    "market_data": market_data,
                    "web_scraping_data": web_scraping_data,
                    "climate_data": climate_data,
                    "market_analysis_data": market_analysis_data,
                    "crop_recommendations": crop_recommendations,
                    "location": location,
                    "season": season
                },
                "recommendations": self._extract_recommendations_from_data(crop_recommendations),
                "warnings": self._extract_warnings_from_data(weather_data, market_data),
                "metadata": {"model": "gemini", "tools_used": list(tools.keys())}
            }
            
        except Exception as e:
            self.logger.error(f"Error in crop selector agent: {e}")
            # Fallback to traditional method
            return await self._handle_traditional(inputs)
    
    def _extract_crop_from_query(self, query: str) -> Optional[str]:
        """Extract mentioned crop from user query"""
        query_lower = query.lower()
        crops = ["wheat", "rice", "maize", "cotton", "sugarcane", "groundnut", "soybean", 
                "barley", "mustard", "chickpea", "lentil", "potato", "onion", "tomato"]
        
        for crop in crops:
            if crop in query_lower:
                return crop
        return None
    
    def _extract_recommendations_from_data(self, crop_data: Dict[str, Any]) -> List[str]:
        """Extract recommendations from crop data"""
        recommendations = []
        
        if isinstance(crop_data, dict):
            if "recommended_crops" in crop_data:
                crops = crop_data["recommended_crops"]
                if isinstance(crops, list):
                    recommendations.append(f"Consider these crops: {', '.join(crops[:3])}")
            
            if "market_analysis" in crop_data:
                market = crop_data["market_analysis"]
                if isinstance(market, dict) and "profitability" in market:
                    recommendations.append(f"Market analysis: {market['profitability']}")
        
        return recommendations
    
    def _extract_warnings_from_data(self, weather_data: Dict[str, Any], market_data: Dict[str, Any]) -> List[str]:
        """Extract warnings from weather and market data"""
        warnings = []
        
        if isinstance(weather_data, dict):
            if "agricultural_impact" in weather_data:
                impact = weather_data["agricultural_impact"]
                if isinstance(impact, dict) and "risks" in impact:
                    warnings.append(f"Weather risks: {impact['risks']}")
        
        if isinstance(market_data, dict):
            if "market_risks" in market_data:
                risks = market_data["market_risks"]
                if isinstance(risks, list):
                    warnings.extend([f"Market risk: {risk}" for risk in risks[:2]])
        
        return warnings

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


