from __future__ import annotations
from typing import Dict, Any, List
import math
from datetime import datetime

from core.base_agent.enhanced_base_agent import EnhancedBaseAgent
from services.tools import YieldModelTool
from services.gemini_service import gemini_service


class YieldPredictorAgent(EnhancedBaseAgent):
    name = "yield_predictor_agent"
    description = "Estimates crop yields using farm-specific historical data, agronomic variables, and forecast conditions"

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Predict crop yields using trained model tools and climate data"""
        tools = inputs.get("tools", {})
        context = inputs.get("context", {})
        query = inputs.get("query", "")

        crops = context.get("crops", inputs.get("crops", []))
        soil_data = context.get("soil_data", inputs.get("soil_data", {}))
        weather_forecast = context.get("weather_forecast", inputs.get("weather_forecast", {}))
        historical_yields = context.get("historical_yields", inputs.get("historical_yields", {}))
        field_conditions = context.get("field_conditions", inputs.get("field_conditions", {}))
        management_practices = context.get("management_practices", inputs.get("management_practices", {}))
        region = context.get("farm_location", inputs.get("location", "unknown"))

        climate_data = {}
        model_info = {}
        yield_predictions = {}
        confidence_scores = {}
        risk_factors = {}

        if "yield_model" in tools:
            try:
                climate_data = await tools["yield_model"].load_climate_data(region, crops[0] if crops else "wheat", years=10)
            except Exception as e:
                self.logger.warning(f"Failed to load climate data: {e}")

            try:
                model_info = await tools["yield_model"].train_yield_model(historical_yields, climate_data, {
                    "soil": soil_data,
                    "field": field_conditions,
                    "management": management_practices
                })
            except Exception as e:
                self.logger.warning(f"Failed to train yield model: {e}")

        model_id = model_info.get("model_id", "baseline")

        for crop in crops:
            if "yield_model" in tools and model_id:
                try:
                    pred = await tools["yield_model"].predict_yield(model_id, crop, soil_data, weather_forecast, management_practices)
                    yield_predictions[crop] = pred.get("predicted_yield", 0)
                    confidence_scores[crop] = pred.get("confidence", 0.7)
                    risk_factors[crop] = pred.get("risk_factors", [])
                except Exception as e:
                    self.logger.warning(f"Failed to predict yield for {crop}: {e}")
            else:
                # Fallback to heuristic
                prediction = self._predict_crop_yield(
                    crop, soil_data, weather_forecast,
                    historical_yields.get(crop, []),
                    field_conditions, management_practices
                )
                yield_predictions[crop] = prediction["yield"]
                confidence_scores[crop] = prediction["confidence"]
                risk_factors[crop] = prediction["risk_factors"]

        total_yield = sum(yield_predictions.values())
        optimization_recommendations = self._generate_optimization_recommendations(
            yield_predictions, risk_factors, management_practices
        )

        prompt = f"""
You are a yield prediction specialist. Summarize model results and provide actionable advice.

Query: "{query}"
Region: {region}
Model: {model_id}
Climate: {json.dumps(climate_data.get('anomalies', {}), indent=2)}
Predictions: {json.dumps(yield_predictions, indent=2)}
Confidence: {json.dumps(confidence_scores, indent=2)}
Risks: {json.dumps(risk_factors, indent=2)}
"""
        response = await gemini_service.generate_response(prompt, {"agent": self.name, "task": "yield_prediction"})

        return {
            "agent": self.name,
            "success": True,
            "response": response,
            "data": {
                "crops": crops,
                "yield_predictions": yield_predictions,
                "confidence_scores": confidence_scores,
                "risk_factors": risk_factors,
                "total_farm_yield": total_yield,
                "climate_data": climate_data,
                "model_info": model_info,
                "seasonal_adjustments": self._calculate_seasonal_adjustments(weather_forecast)
            },
            "optimization_recommendations": optimization_recommendations,
            "prediction_accuracy": self._estimate_prediction_accuracy(historical_yields),
            "metadata": {"model": "gemini", "tools_used": list(tools.keys())}
        }
    
    def _predict_crop_yield(self, crop: str, soil_data: Dict, weather: Dict, 
                           historical: List[float], field_conditions: Dict, 
                           management: Dict) -> Dict[str, Any]:
        """Predict yield for a specific crop"""
        
        # Base yield potential for different crops (tons per acre)
        base_yields = {
            "wheat": 2.5,
            "maize": 3.0,
            "rice": 2.8,
            "pulses": 1.2,
            "cotton": 0.8,
            "sugarcane": 35.0,
            "soybeans": 1.8,
            "sunflower": 1.5
        }
        
        base_yield = base_yields.get(crop.lower(), 2.0)
        
        # Calculate yield adjustments based on various factors
        soil_adjustment = self._calculate_soil_adjustment(soil_data, crop)
        weather_adjustment = self._calculate_weather_adjustment(weather, crop)
        historical_adjustment = self._calculate_historical_adjustment(historical)
        field_adjustment = self._calculate_field_adjustment(field_conditions, crop)
        management_adjustment = self._calculate_management_adjustment(management, crop)
        
        # Calculate final yield prediction
        predicted_yield = base_yield * soil_adjustment * weather_adjustment * \
                         historical_adjustment * field_adjustment * management_adjustment
        
        # Calculate confidence score
        confidence = self._calculate_confidence_score(
            soil_data, weather, historical, field_conditions, management
        )
        
        # Identify risk factors
        risk_factors = self._identify_risk_factors(
            soil_data, weather, field_conditions, management
        )
        
        return {
            "yield": round(predicted_yield, 2),
            "confidence": confidence,
            "risk_factors": risk_factors,
            "adjustments": {
                "soil": soil_adjustment,
                "weather": weather_adjustment,
                "historical": historical_adjustment,
                "field": field_adjustment,
                "management": management_adjustment
            }
        }
    
    def _calculate_soil_adjustment(self, soil_data: Dict, crop: str) -> float:
        """Calculate yield adjustment based on soil conditions"""
        adjustment = 1.0
        
        # pH adjustment
        ph = soil_data.get("ph", 7.0)
        if crop in ["wheat", "maize"]:
            if 6.0 <= ph <= 7.5:
                adjustment *= 1.1
            elif ph < 5.5 or ph > 8.0:
                adjustment *= 0.8
        
        # NPK adjustment
        npk = soil_data.get("npk", {})
        nitrogen = npk.get("nitrogen", 0)
        phosphorus = npk.get("phosphorus", 0)
        potassium = npk.get("potassium", 0)
        
        # Nitrogen adjustment
        if crop in ["maize", "wheat"]:
            if nitrogen >= 150:
                adjustment *= 1.2
            elif nitrogen < 50:
                adjustment *= 0.7
        
        # Phosphorus adjustment
        if phosphorus >= 30:
            adjustment *= 1.1
        elif phosphorus < 10:
            adjustment *= 0.8
        
        # Organic matter adjustment
        organic_matter = soil_data.get("organic_matter", 2.0)
        if organic_matter >= 3.0:
            adjustment *= 1.15
        elif organic_matter < 1.0:
            adjustment *= 0.85
        
        return round(adjustment, 3)
    
    def _calculate_weather_adjustment(self, weather: Dict, crop: str) -> float:
        """Calculate yield adjustment based on weather forecast"""
        adjustment = 1.0
        
        # Temperature adjustment
        avg_temp = weather.get("average_temperature", 25)
        if crop in ["wheat", "maize"]:
            if 20 <= avg_temp <= 30:
                adjustment *= 1.1
            elif avg_temp < 15 or avg_temp > 35:
                adjustment *= 0.8
        
        # Rainfall adjustment
        rainfall = weather.get("total_rainfall", 100)
        if crop in ["rice"]:
            if rainfall >= 150:
                adjustment *= 1.2
            elif rainfall < 80:
                adjustment *= 0.6
        elif crop in ["wheat", "maize"]:
            if 80 <= rainfall <= 120:
                adjustment *= 1.1
            elif rainfall < 50 or rainfall > 200:
                adjustment *= 0.8
        
        # Drought stress
        drought_days = weather.get("drought_days", 0)
        if drought_days > 30:
            adjustment *= 0.7
        elif drought_days > 15:
            adjustment *= 0.9
        
        return round(adjustment, 3)
    
    def _calculate_historical_adjustment(self, historical_yields: List[float]) -> float:
        """Calculate adjustment based on historical yield data"""
        if not historical_yields:
            return 1.0
        
        # Calculate trend
        if len(historical_yields) >= 3:
            recent_avg = sum(historical_yields[-3:]) / 3
            older_avg = sum(historical_yields[:-3]) / len(historical_yields[:-3]) if len(historical_yields) > 3 else recent_avg
            
            if recent_avg > older_avg:
                return 1.05  # Improving trend
            elif recent_avg < older_avg:
                return 0.95  # Declining trend
        
        return 1.0
    
    def _calculate_field_adjustment(self, field_conditions: Dict, crop: str) -> float:
        """Calculate adjustment based on field conditions"""
        adjustment = 1.0
        
        # Field slope
        slope = field_conditions.get("slope", "flat")
        if slope == "steep":
            adjustment *= 0.8
        elif slope == "moderate":
            adjustment *= 0.9
        
        # Drainage
        drainage = field_conditions.get("drainage", "good")
        if drainage == "poor":
            adjustment *= 0.85
        elif drainage == "excellent":
            adjustment *= 1.1
        
        # Field size efficiency
        field_size = field_conditions.get("field_size_acres", 10)
        if 5 <= field_size <= 20:
            adjustment *= 1.05  # Optimal field size
        elif field_size < 2:
            adjustment *= 0.9  # Too small for efficient operations
        
        # Erosion
        erosion = field_conditions.get("erosion", "low")
        if erosion == "high":
            adjustment *= 0.8
        elif erosion == "moderate":
            adjustment *= 0.9
        
        return round(adjustment, 3)
    
    def _calculate_management_adjustment(self, management: Dict, crop: str) -> float:
        """Calculate adjustment based on management practices"""
        adjustment = 1.0
        
        # Irrigation
        irrigation = management.get("irrigation", "rainfed")
        if irrigation == "drip":
            adjustment *= 1.15
        elif irrigation == "sprinkler":
            adjustment *= 1.1
        elif irrigation == "flood":
            adjustment *= 1.05
        
        # Fertilizer application
        fertilizer_timing = management.get("fertilizer_timing", "standard")
        if fertilizer_timing == "optimal":
            adjustment *= 1.1
        elif fertilizer_timing == "poor":
            adjustment *= 0.9
        
        # Pest management
        pest_management = management.get("pest_management", "conventional")
        if pest_management == "integrated":
            adjustment *= 1.05
        elif pest_management == "none":
            adjustment *= 0.8
        
        # Weed management
        weed_management = management.get("weed_management", "herbicide")
        if weed_management == "integrated":
            adjustment *= 1.05
        elif weed_management == "manual":
            adjustment *= 0.95
        
        # Crop rotation
        rotation = management.get("crop_rotation", False)
        if rotation:
            adjustment *= 1.1
        
        return round(adjustment, 3)
    
    def _calculate_confidence_score(self, soil_data: Dict, weather: Dict, 
                                  historical: List[float], field_conditions: Dict, 
                                  management: Dict) -> float:
        """Calculate confidence score for yield prediction"""
        confidence = 0.5  # Base confidence
        
        # Data availability factors
        if soil_data:
            confidence += 0.1
        if weather:
            confidence += 0.1
        if len(historical) >= 3:
            confidence += 0.15
        if field_conditions:
            confidence += 0.1
        if management:
            confidence += 0.05
        
        # Data quality factors
        if soil_data.get("ph") and soil_data.get("npk"):
            confidence += 0.1
        if weather.get("average_temperature") and weather.get("total_rainfall"):
            confidence += 0.1
        
        return min(confidence, 1.0)
    
    def _identify_risk_factors(self, soil_data: Dict, weather: Dict, 
                              field_conditions: Dict, management: Dict) -> List[str]:
        """Identify potential risk factors affecting yield"""
        risks = []
        
        # Soil risks
        ph = soil_data.get("ph", 7.0)
        if ph < 5.5 or ph > 8.0:
            risks.append("Suboptimal soil pH")
        
        npk = soil_data.get("npk", {})
        if npk.get("nitrogen", 0) < 50:
            risks.append("Low nitrogen levels")
        if npk.get("phosphorus", 0) < 10:
            risks.append("Low phosphorus levels")
        
        # Weather risks
        if weather.get("drought_days", 0) > 15:
            risks.append("Extended drought conditions")
        if weather.get("average_temperature", 25) > 35:
            risks.append("High temperature stress")
        
        # Field risks
        if field_conditions.get("drainage") == "poor":
            risks.append("Poor field drainage")
        if field_conditions.get("erosion") == "high":
            risks.append("High soil erosion")
        
        # Management risks
        if management.get("pest_management") == "none":
            risks.append("No pest management")
        if not management.get("crop_rotation", False):
            risks.append("No crop rotation")
        
        return risks
    
    def _generate_optimization_recommendations(self, yield_predictions: Dict, 
                                             risk_factors: Dict, 
                                             management: Dict) -> List[str]:
        """Generate recommendations to optimize yields"""
        recommendations = []
        
        # Identify low-yield crops
        if not yield_predictions:
            return ["No yield predictions available for optimization recommendations"]
        avg_yield = sum(yield_predictions.values()) / len(yield_predictions)
        for crop, yield_val in yield_predictions.items():
            if yield_val < avg_yield * 0.8:
                recommendations.append(f"Focus on improving {crop} yields through better management")
        
        # Address common risk factors
        all_risks = []
        for risks in risk_factors.values():
            all_risks.extend(risks)
        
        if "Low nitrogen levels" in all_risks:
            recommendations.append("Consider increasing nitrogen fertilizer application")
        if "Extended drought conditions" in all_risks:
            recommendations.append("Implement drought-resistant crop varieties or irrigation")
        if "Poor field drainage" in all_risks:
            recommendations.append("Improve field drainage through land leveling or drainage systems")
        if "No crop rotation" in all_risks:
            recommendations.append("Implement crop rotation to improve soil health and reduce pest pressure")
        
        # General optimization tips
        recommendations.extend([
            "Monitor soil moisture regularly and adjust irrigation accordingly",
            "Apply fertilizers at optimal growth stages",
            "Implement integrated pest management practices",
            "Consider precision agriculture technologies for better resource management"
        ])
        
        return recommendations
    
    def _estimate_prediction_accuracy(self, historical_yields: Dict) -> float:
        """Estimate prediction accuracy based on historical data"""
        if not historical_yields:
            return 0.7  # Default accuracy
        
        # Calculate accuracy based on data availability and consistency
        total_accuracy = 0
        count = 0
        
        for crop, yields in historical_yields.items():
            if len(yields) >= 3:
                # Calculate coefficient of variation
                mean_yield = sum(yields) / len(yields)
                variance = sum((y - mean_yield) ** 2 for y in yields) / len(yields)
                cv = math.sqrt(variance) / mean_yield if mean_yield > 0 else 0
                
                # Higher CV means lower accuracy
                accuracy = max(0.5, 1.0 - cv)
                total_accuracy += accuracy
                count += 1
        
        return round(total_accuracy / count if count > 0 else 0.7, 2)
    
    def _calculate_seasonal_adjustments(self, weather: Dict) -> Dict[str, float]:
        """Calculate seasonal adjustments for yield predictions"""
        adjustments = {}
        
        # Get current season
        current_month = datetime.now().month
        
        # Seasonal adjustments for different crops
        if 3 <= current_month <= 5:  # Spring
            adjustments = {
                "wheat": 1.1,  # Good growing conditions
                "maize": 1.0,  # Planting season
                "rice": 1.05,  # Early growing
                "pulses": 1.0
            }
        elif 6 <= current_month <= 8:  # Summer
            adjustments = {
                "wheat": 0.9,  # Harvest stress
                "maize": 1.15,  # Peak growing
                "rice": 1.2,   # Peak growing
                "pulses": 1.1
            }
        elif 9 <= current_month <= 11:  # Fall
            adjustments = {
                "wheat": 1.0,  # Planting
                "maize": 0.9,  # Harvest
                "rice": 0.95,  # Late growing
                "pulses": 1.05
            }
        else:  # Winter
            adjustments = {
                "wheat": 0.8,  # Dormant
                "maize": 0.0,  # Not growing
                "rice": 0.0,   # Not growing
                "pulses": 0.9
            }
        
        return adjustments
