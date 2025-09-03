import google.generativeai as genai
import asyncio
from typing import Dict, Any, List
from config.settings import settings
from core.utils.logger import get_logger

class GeminiService:
    def __init__(self):
        self.logger = get_logger("gemini_service")
        self.model = None
        self._initialize_gemini()
    
    def _initialize_gemini(self):
        """Initialize Gemini API"""
        try:
            if not settings.gemini_api_key:
                self.logger.warning("GEMINI_API_KEY not found in environment variables")
                return
            
            genai.configure(api_key=settings.gemini_api_key)
            self.model = genai.GenerativeModel(settings.gemini_model)
            self.logger.info("Gemini API initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize Gemini API: {e}")
    
    async def generate_response(self, prompt: str, context: Dict[str, Any] = None) -> str:
        """Generate response using Gemini API"""
        if not self.model:
            return "Gemini API not available. Please check your API key configuration."
        
        try:
            # Build the full prompt with context
            full_prompt = self._build_prompt(prompt, context)
            
            # Generate response
            safety_settings = None
            # Prefer concise JSON responses; cap tokens
            generation_config = {
                "temperature": min(0.4, settings.gemini_temperature or 0.4),
                "max_output_tokens": min(512, settings.gemini_max_output_tokens or 512),
            }
            response = await asyncio.wait_for(
                asyncio.to_thread(
                    self.model.generate_content,
                    full_prompt,
                    generation_config=generation_config,
                    safety_settings=safety_settings
                ),
                timeout=settings.gemini_request_timeout
            )
            
            # Ensure trimmed minimal text
            return (response.text or "").strip()
        except Exception as e:
            self.logger.error(f"Error generating response: {e}")
            return f"Error generating response: {str(e)}"
    
    def _build_prompt(self, prompt: str, context: Dict[str, Any] = None) -> str:
        """Build a comprehensive prompt with context"""
        base_prompt = f"""
You are FarmXpert, an AI agricultural expert system. You provide accurate, practical advice to farmers based on scientific agricultural knowledge.

Context: {context or {}}

Farmer's Question: {prompt}

Please provide:
1. A clear, actionable answer
2. Specific recommendations based on the context
3. Scientific reasoning behind your advice
4. Any relevant warnings or considerations

Answer in a helpful, educational tone suitable for farmers of all experience levels.
"""
        return base_prompt
    
    async def analyze_soil_data(self, soil_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze soil data using Gemini"""
        prompt = f"""
Analyze this soil data and provide recommendations:
Soil pH: {soil_data.get('ph', 'Unknown')}
Nitrogen (N): {soil_data.get('nitrogen', 'Unknown')} ppm
Phosphorus (P): {soil_data.get('phosphorus', 'Unknown')} ppm
Potassium (K): {soil_data.get('potassium', 'Unknown')} ppm
Organic Matter: {soil_data.get('organic_matter', 'Unknown')}%

Provide analysis in JSON format with:
- soil_health_score (0-100)
- recommendations (list of actions)
- suitable_crops (list of crops)
- fertilizer_needs (specific recommendations)
"""
        
        response = await self.generate_response(prompt, {"data_type": "soil_analysis"})
        return self._parse_json_response(response)
    
    async def recommend_crops(self, location: str, season: str, soil_data: Dict[str, Any]) -> Dict[str, Any]:
        """Recommend crops using Gemini"""
        prompt = f"""
Based on the following information, recommend the best crops to plant:

Location: {location}
Season: {season}
Soil Data: {soil_data}

Provide recommendations in JSON format with:
- recommended_crops (list with reasons)
- crop_priorities (high/medium/low)
- expected_yields
- market_demand_analysis
- risk_assessment
"""
        
        response = await self.generate_response(prompt, {"data_type": "crop_recommendation"})
        return self._parse_json_response(response)
    
    async def analyze_weather_impact(self, weather_data: Dict[str, Any], crops: List[str]) -> Dict[str, Any]:
        """Analyze weather impact on crops"""
        prompt = f"""
Analyze the impact of this weather data on the following crops:

Weather Data: {weather_data}
Current Crops: {crops}

Provide analysis in JSON format with:
- weather_risks (list of risks)
- recommended_actions (list of actions)
- crop_vulnerability (which crops are most affected)
- timing_recommendations (when to take actions)
"""
        
        response = await self.generate_response(prompt, {"data_type": "weather_analysis"})
        return self._parse_json_response(response)
    
    async def optimize_farm_operations(self, farm_data: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize farm operations"""
        prompt = f"""
Optimize farm operations based on this data:

Farm Size: {farm_data.get('size', 'Unknown')} acres
Current Crops: {farm_data.get('crops', [])}
Available Equipment: {farm_data.get('equipment', [])}
Labor Availability: {farm_data.get('labor', 'Unknown')}
Budget: {farm_data.get('budget', 'Unknown')}

Provide optimization in JSON format with:
- task_schedule (daily/weekly tasks)
- resource_allocation (how to use resources efficiently)
- cost_optimization (ways to reduce costs)
- yield_improvement (ways to increase yields)
- risk_mitigation (ways to reduce risks)
"""
        
        response = await self.generate_response(prompt, {"data_type": "farm_optimization"})
        return self._parse_json_response(response)
    
    async def predict_yield(self, historical_data: Dict[str, Any], current_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """Predict crop yield"""
        prompt = f"""
Predict crop yield based on:

Historical Data: {historical_data}
Current Conditions: {current_conditions}

Provide prediction in JSON format with:
- predicted_yield (tons per acre)
- confidence_level (0-100)
- factors_affecting_yield (list of factors)
- recommendations_for_improvement (list of actions)
- risk_factors (list of risks)
"""
        
        response = await self.generate_response(prompt, {"data_type": "yield_prediction"})
        return self._parse_json_response(response)
    
    async def analyze_market_trends(self, crop_data: Dict[str, Any], market_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze market trends"""
        prompt = f"""
Analyze market trends for:

Crops: {crop_data.get('crops', [])}
Market Data: {market_data}

Provide analysis in JSON format with:
- price_trends (current and predicted prices)
- market_opportunities (best selling times)
- risk_assessment (market risks)
- recommendations (when to sell)
- alternative_markets (other selling options)
"""
        
        response = await self.generate_response(prompt, {"data_type": "market_analysis"})
        return self._parse_json_response(response)
    
    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        """Parse JSON response from Gemini"""
        try:
            import json
            # Extract JSON from response if it's wrapped in markdown
            if '```json' in response:
                start = response.find('```json') + 7
                end = response.find('```', start)
                json_str = response[start:end].strip()
            else:
                # Try to find JSON in the response
                start = response.find('{')
                end = response.rfind('}') + 1
                json_str = response[start:end]
            
            return json.loads(json_str)
        except Exception as e:
            self.logger.error(f"Failed to parse JSON response: {e}")
            return {
                "error": "Failed to parse response",
                "raw_response": response
            }

# Global instance
gemini_service = GeminiService()
