from __future__ import annotations
from typing import Dict, Any, List
from datetime import datetime, timedelta

from core.base_agent.enhanced_base_agent import EnhancedBaseAgent


class WeatherWatcherAgent(EnhancedBaseAgent):
    name = "weather_watcher"
    description = "Monitors weather conditions and issues time-sensitive guidance (e.g., avoid fertilizing before rain)"

    def _get_system_prompt(self) -> str:
        return """You are a Weather Watcher Agent specializing in providing weather-based farming guidance.

Your expertise includes:
- Weather forecast analysis for farming activities
- Timing recommendations for field operations
- Weather risk assessment and alerts
- Seasonal weather pattern analysis
- Climate-adaptive farming strategies

Always provide practical, time-sensitive recommendations based on current and forecasted weather conditions."""

    def _get_examples(self) -> List[Dict[str, str]]:
        return [
            {
                "input": "Should I apply fertilizer today?",
                "output": "Based on the weather forecast, I recommend postponing fertilizer application as rain is expected tomorrow. This will help the fertilizer absorb better into the soil."
            },
            {
                "input": "When is the best time to spray pesticides?",
                "output": "The best time for pesticide spraying is early morning (6-8 AM) when wind speeds are low and humidity is moderate. Avoid spraying during high wind or rain conditions."
            }
        ]

    async def _handle_traditional(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Handle weather analysis using traditional logic"""
        query = inputs.get("query", "")
        location = inputs.get("location", "unknown")
        planned_activities = inputs.get("planned_activities", [])
        entities = inputs.get("entities", {})
        
        # Generate weather forecast (in real implementation, this would call weather API)
        forecast = self._generate_weather_forecast(location)
        
        # Analyze weather for farming activities
        analysis = self._analyze_weather_for_farming(forecast, planned_activities)
        
        # Generate recommendations and alerts
        recommendations = self._generate_weather_recommendations(forecast, analysis)
        alerts = self._generate_weather_alerts(forecast, analysis)
        insights = self._generate_weather_insights(forecast, location)
        
        # Determine best farming window
        best_window = self._determine_best_farming_window(forecast)
        
        return {
            "agent": self.name,
            "success": True,
            "response": f"Weather analysis for {location}: {analysis['summary']}",
            "recommendations": recommendations,
            "warnings": alerts,
            "insights": insights,
            "data": {
                "location": location,
                "weather_forecast": forecast,
                "analysis": analysis,
                "best_farming_window": best_window,
                "weather_risk_level": analysis.get("risk_level", "low")
            },
            "confidence": 0.85
        }

    def _generate_weather_forecast(self, location: str) -> Dict[str, Any]:
        """Generate weather forecast (mock data - in real implementation, call weather API)"""
        # This is mock data - in production, integrate with weather APIs like OpenWeatherMap
        base_temp = 25
        base_humidity = 70
        base_wind = 10
        
        # Simulate seasonal variations
        current_month = datetime.now().month
        if current_month in [12, 1, 2]:  # Winter
            base_temp -= 5
            base_humidity += 10
        elif current_month in [6, 7, 8, 9]:  # Monsoon
            base_temp += 2
            base_humidity += 15
            base_wind += 5
        
        forecast = {
            "today": {
                "temp": base_temp,
                "humidity": base_humidity,
                "precipitation": 0,
                "wind": base_wind,
                "condition": "partly_cloudy"
            },
            "tomorrow": {
                "temp": base_temp - 2,
                "humidity": base_humidity + 10,
                "precipitation": 15 if current_month in [6, 7, 8, 9] else 5,
                "wind": base_wind + 3,
                "condition": "rainy" if current_month in [6, 7, 8, 9] else "cloudy"
            },
            "day_after": {
                "temp": base_temp - 1,
                "humidity": base_humidity + 5,
                "precipitation": 25 if current_month in [6, 7, 8, 9] else 10,
                "wind": base_wind + 2,
                "condition": "rainy" if current_month in [6, 7, 8, 9] else "partly_cloudy"
            }
        }
        
        return forecast

    def _analyze_weather_for_farming(self, forecast: Dict[str, Any], planned_activities: List[str]) -> Dict[str, Any]:
        """Analyze weather conditions for farming activities"""
        analysis = {
            "summary": "",
            "risk_level": "low",
            "suitable_activities": [],
            "unsuitable_activities": [],
            "weather_concerns": []
        }
        
        today = forecast["today"]
        tomorrow = forecast["tomorrow"]
        
        # Analyze precipitation
        if tomorrow["precipitation"] > 10:
            analysis["weather_concerns"].append("Rain expected tomorrow")
            analysis["unsuitable_activities"].extend(["fertilizer_application", "pesticide_spraying"])
            analysis["risk_level"] = "medium"
        
        if today["precipitation"] > 5:
            analysis["weather_concerns"].append("Current rain conditions")
            analysis["unsuitable_activities"].extend(["field_work", "harvesting"])
        
        # Analyze wind conditions
        if today["wind"] > 15:
            analysis["weather_concerns"].append("High wind conditions")
            analysis["unsuitable_activities"].extend(["pesticide_spraying", "aerial_application"])
            analysis["risk_level"] = "high" if analysis["risk_level"] == "low" else "high"
        
        # Analyze temperature
        if today["temp"] > 35:
            analysis["weather_concerns"].append("High temperature")
            analysis["unsuitable_activities"].extend(["manual_labor", "transplanting"])
        
        # Determine suitable activities
        if today["precipitation"] == 0 and today["wind"] < 15:
            analysis["suitable_activities"].extend(["field_preparation", "planting", "irrigation"])
        
        if tomorrow["precipitation"] > 20:
            analysis["suitable_activities"].append("post_rain_activities")
        
        # Generate summary
        if analysis["weather_concerns"]:
            analysis["summary"] = f"Weather concerns: {', '.join(analysis['weather_concerns'])}"
        else:
            analysis["summary"] = "Favorable weather conditions for most farming activities"
        
        return analysis

    def _generate_weather_recommendations(self, forecast: Dict[str, Any], analysis: Dict[str, Any]) -> List[str]:
        """Generate weather-based recommendations"""
        recommendations = []
        
        tomorrow = forecast["tomorrow"]
        today = forecast["today"]
        
        # Rain-based recommendations
        if tomorrow["precipitation"] > 10:
            recommendations.append("Postpone fertilizer application - rain expected tomorrow")
            if tomorrow["precipitation"] > 20:
                recommendations.append("Good time for transplanting after rain")
        
        # Wind-based recommendations
        if today["wind"] > 15:
            recommendations.append("Avoid pesticide spraying due to high wind")
        elif today["wind"] < 5:
            recommendations.append("Ideal conditions for pesticide application")
        
        # Temperature-based recommendations
        if today["temp"] > 35:
            recommendations.append("Schedule field work for early morning or evening")
        elif 20 <= today["temp"] <= 30:
            recommendations.append("Optimal temperature for most farming activities")
        
        # Humidity-based recommendations
        if today["humidity"] > 80:
            recommendations.append("High humidity - monitor for fungal diseases")
        elif today["humidity"] < 40:
            recommendations.append("Low humidity - ensure adequate irrigation")
        
        return recommendations[:4]  # Limit to 4 recommendations

    def _generate_weather_alerts(self, forecast: Dict[str, Any], analysis: Dict[str, Any]) -> List[str]:
        """Generate weather alerts"""
        alerts = []
        
        tomorrow = forecast["tomorrow"]
        today = forecast["today"]
        
        # Precipitation alerts
        if tomorrow["precipitation"] > 15:
            alerts.append(f"Rain alert: {tomorrow['precipitation']}mm expected tomorrow")
        
        # Wind alerts
        if today["wind"] > 20:
            alerts.append("High wind warning: Avoid outdoor activities")
        elif today["wind"] > 15:
            alerts.append("Moderate wind: Be cautious with spraying activities")
        
        # Temperature alerts
        if today["temp"] > 40:
            alerts.append("Heat wave warning: Avoid outdoor work during peak hours")
        elif today["temp"] < 5:
            alerts.append("Frost warning: Protect sensitive crops")
        
        # Humidity alerts
        if today["humidity"] > 90:
            alerts.append("Very high humidity: Risk of fungal diseases")
        
        return alerts[:3]  # Limit to 3 alerts

    def _generate_weather_insights(self, forecast: Dict[str, Any], location: str) -> List[str]:
        """Generate weather insights"""
        insights = []
        
        # Seasonal insights
        current_month = datetime.now().month
        if current_month in [6, 7, 8, 9]:
            insights.append("Monsoon season: Plan for water management and disease prevention")
        elif current_month in [12, 1, 2]:
            insights.append("Winter season: Focus on cold-resistant crops and frost protection")
        elif current_month in [3, 4, 5]:
            insights.append("Summer season: Ensure adequate irrigation and heat management")
        
        # Weather pattern insights
        if forecast["tomorrow"]["precipitation"] > forecast["today"]["precipitation"]:
            insights.append("Increasing precipitation trend - plan accordingly")
        
        if forecast["today"]["wind"] > 12:
            insights.append("Windy conditions - consider wind-resistant crop varieties")
        
        return insights[:2]  # Limit to 2 insights

    def _determine_best_farming_window(self, forecast: Dict[str, Any]) -> str:
        """Determine the best time window for farming activities"""
        today = forecast["today"]
        
        # Check current conditions
        if today["precipitation"] > 5:
            return "Wait for rain to stop"
        elif today["wind"] > 15:
            return "Early morning (6-8 AM) when wind is calmer"
        elif today["temp"] > 35:
            return "Early morning (6-10 AM) or evening (4-6 PM)"
        else:
            return "Today morning (6-10 AM) - optimal conditions"
