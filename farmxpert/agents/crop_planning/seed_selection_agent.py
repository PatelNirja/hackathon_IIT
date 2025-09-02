from __future__ import annotations
from typing import Dict, Any

from core.base_agent.enhanced_base_agent import EnhancedBaseAgent
from services.gemini_service import gemini_service


class SeedSelectionAgent(EnhancedBaseAgent):
    name = "seed_selection"
    description = "Suggests optimal seed varieties (hybrid, GMO, traditional) tailored to crop choice and farmer goals"

    async def handle(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        context = inputs.get("context", {})
        crop = inputs.get("entities", {}).get("crop") or inputs.get("crop", "wheat")
        goals = context.get("preferences", {}).get("goal", "high_yield")
        budget = context.get("preferences", {}).get("budget", "medium")
        location = context.get("farm_location", inputs.get("location", "unknown"))
        
        # Seed variety recommendations based on crop and goals
        seed_recommendations = {
            "wheat": {
                "high_yield": [
                    {"variety": "HD-3086", "type": "Hybrid", "yield_potential": "65-70 q/ha", "price": "₹2800/bag"},
                    {"variety": "PBW-723", "type": "Hybrid", "yield_potential": "60-65 q/ha", "price": "₹2600/bag"}
                ],
                "disease_resistant": [
                    {"variety": "HD-2967", "type": "Traditional", "yield_potential": "55-60 q/ha", "price": "₹1800/bag"},
                    {"variety": "PBW-550", "type": "Traditional", "yield_potential": "50-55 q/ha", "price": "₹1600/bag"}
                ]
            },
            "rice": {
                "high_yield": [
                    {"variety": "Pusa-1121", "type": "Hybrid", "yield_potential": "45-50 q/ha", "price": "₹3200/bag"},
                    {"variety": "PR-126", "type": "Hybrid", "yield_potential": "40-45 q/ha", "price": "₹3000/bag"}
                ]
            },
            "maize": {
                "high_yield": [
                    {"variety": "Pioneer-3396", "type": "GMO", "yield_potential": "80-85 q/ha", "price": "₹4500/bag"},
                    {"variety": "DKC-9141", "type": "Hybrid", "yield_potential": "75-80 q/ha", "price": "₹4200/bag"}
                ]
            }
        }
        
        recommendations = seed_recommendations.get(crop, {}).get(goals, [])
        
        # Filter by budget
        if budget == "low":
            recommendations = [r for r in recommendations if r["price"] < "₹2500"]
        elif budget == "high":
            recommendations = [r for r in recommendations if r["price"] > "₹3000"]
        
        # Call Gemini to enrich with variety notes and local suitability
        prompt = f"""
Provide seed variety recommendations for crop: {crop}
Location: {location}
Farmer goal: {goals}
Budget: {budget}
Known options: {recommendations}

Return JSON with fields: response (markdown), recommendations (array of objects with variety, notes), warnings (array), insights (array).
"""
        llm = await gemini_service.generate_response(prompt, {"agent": self.name})
        # Basic guard: if LLM fails, fall back to static response below
        enriched = llm if isinstance(llm, str) else ""
        response = enriched or f"Seed recommendations for {crop} in {location}: {', '.join([r['variety'] for r in recommendations[:3]])}"
        
        return {
            "agent": self.name,
            "success": True,
            "response": response,
            "recommendations": recommendations,
            "data": {"crop": crop, "location": location, "goal": goals, "budget": budget},
            "metadata": {"model": "gemini"}
        }
