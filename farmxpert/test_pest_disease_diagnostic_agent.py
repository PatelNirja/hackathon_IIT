#!/usr/bin/env python3
"""
Test script for Pest & Disease Diagnostic Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.crop_planning.pest_disease_diagnostic_agent import PestDiseaseDiagnosticAgent
from services.tools import ImageRecognitionTool, VoiceToTextTool, DiseasePredictionTool, PestDiseaseTool


class PestDiseaseDiagnosticAgentTester:
    """Test class for Pest & Disease Diagnostic Agent"""
    
    def __init__(self):
        self.agent = PestDiseaseDiagnosticAgent()
        self.tools = {
            "image_recognition": ImageRecognitionTool(),
            "voice_to_text": VoiceToTextTool(),
            "disease_prediction": DiseasePredictionTool(),
            "pest_disease": PestDiseaseTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING PEST & DISEASE DIAGNOSTIC AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_006"
        }
        
        try:
            # Execute the agent
            result = await self.agent.handle(inputs)
            
            # Display results
            print(f"\nRESULT:")
            print(f"Success: {result.get('success', False)}")
            print(f"Agent: {result.get('agent', 'Unknown')}")
            print(f"Response: {result.get('response', 'No response')}")
            
            if result.get('recommendations'):
                print(f"\nRecommendations:")
                for i, rec in enumerate(result['recommendations'], 1):
                    print(f"  {i}. {rec}")
            
            if result.get('warnings'):
                print(f"\nWarnings:")
                for i, warning in enumerate(result['warnings'], 1):
                    print(f"  {i}. {warning}")
            
            if result.get('data'):
                print(f"\nData Summary:")
                data = result['data']
                for key, value in data.items():
                    if isinstance(value, dict) and len(str(value)) > 100:
                        print(f"  {key}: {type(value).__name__} (large data)")
                    else:
                        print(f"  {key}: {value}")
            
            if result.get('metadata'):
                print(f"\nMetadata:")
                for key, value in result['metadata'].items():
                    print(f"  {key}: {value}")
            
            return result
            
        except Exception as e:
            print(f"\nERROR: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def run_predefined_tests(self):
        """Run a set of predefined tests"""
        test_cases = [
            {
                "name": "Wheat Leaf Blight",
                "prompt": "My wheat leaves have yellow spots and are wilting",
                "context": {
                    "farm_location": "ahmedabad",
                    "crop": "wheat",
                    "symptoms": ["yellow spots", "wilting", "brown edges"],
                    "image_data": {
                        "description": "Yellow spots on wheat leaves with wilting",
                        "severity": "moderate",
                        "affected_area": "30% of field"
                    },
                    "environmental_data": {
                        "temperature": 28,
                        "humidity": 75,
                        "rainfall": "recent heavy rain"
                    }
                }
            },
            {
                "name": "Cotton Aphid Infestation",
                "prompt": "I see small insects on my cotton plants",
                "context": {
                    "farm_location": "Gujarat",
                    "crop": "cotton",
                    "symptoms": ["small insects", "sticky leaves", "yellowing"],
                    "image_data": {
                        "description": "Small green insects on cotton leaves",
                        "severity": "mild",
                        "affected_area": "15% of plants"
                    },
                    "environmental_data": {
                        "temperature": 32,
                        "humidity": 60,
                        "wind": "light"
                    }
                }
            },
            {
                "name": "Rice Blast Disease",
                "prompt": "My rice plants have dark spots on the leaves",
                "context": {
                    "farm_location": "Tamil Nadu",
                    "crop": "rice",
                    "symptoms": ["dark spots", "leaf damage", "reduced growth"],
                    "image_data": {
                        "description": "Dark circular spots on rice leaves",
                        "severity": "severe",
                        "affected_area": "50% of field"
                    },
                    "environmental_data": {
                        "temperature": 30,
                        "humidity": 85,
                        "rainfall": "frequent showers"
                    }
                }
            },
            {
                "name": "Maize Root Rot",
                "prompt": "My maize plants are falling over and roots look brown",
                "context": {
                    "farm_location": "Maharashtra",
                    "crop": "maize",
                    "symptoms": ["falling plants", "brown roots", "stunted growth"],
                    "image_data": {
                        "description": "Maize plants falling over with brown roots",
                        "severity": "severe",
                        "affected_area": "40% of field"
                    },
                    "environmental_data": {
                        "temperature": 26,
                        "humidity": 70,
                        "soil_moisture": "high"
                    }
                }
            },
            {
                "name": "Tomato Early Blight",
                "prompt": "My tomato leaves have brown spots with yellow halos",
                "context": {
                    "farm_location": "Karnataka",
                    "crop": "tomato",
                    "symptoms": ["brown spots", "yellow halos", "leaf drop"],
                    "image_data": {
                        "description": "Brown spots with yellow halos on tomato leaves",
                        "severity": "moderate",
                        "affected_area": "25% of plants"
                    },
                    "environmental_data": {
                        "temperature": 24,
                        "humidity": 80,
                        "rainfall": "intermittent"
                    }
                }
            },
            {
                "name": "Voice Description Test",
                "prompt": "I recorded a voice message describing my crop problems",
                "context": {
                    "farm_location": "Haryana",
                    "crop": "wheat",
                    "symptoms": ["yellowing", "stunted growth"],
                    "voice_data": {
                        "transcription": "My wheat crop is showing yellowing and the plants are not growing properly",
                        "language": "Hindi",
                        "duration": "30 seconds"
                    },
                    "environmental_data": {
                        "temperature": 22,
                        "humidity": 65,
                        "soil_condition": "dry"
                    }
                }
            }
        ]
        
        print(f"\n{'='*80}")
        print(f"RUNNING PREDEFINED TESTS")
        print(f"{'='*80}")
        
        results = []
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n\nTest {i}: {test_case['name']}")
            result = await self.test_agent_with_prompt(
                test_case['prompt'], 
                test_case['context']
            )
            results.append({
                "test_name": test_case['name'],
                "success": result.get('success', False),
                "response_length": len(result.get('response', '')),
                "tools_used": result.get('metadata', {}).get('tools_used', [])
            })
        
        # Summary
        print(f"\n\n{'='*80}")
        print(f"TEST SUMMARY")
        print(f"{'='*80}")
        successful_tests = sum(1 for r in results if r['success'])
        print(f"Successful tests: {successful_tests}/{len(results)}")
        
        for result in results:
            status = "✓" if result['success'] else "✗"
            print(f"{status} {result['test_name']}: {result['response_length']} chars, tools: {result['tools_used']}")
    
    async def interactive_test(self):
        """Interactive testing mode"""
        print(f"\n{'='*80}")
        print(f"INTERACTIVE TESTING MODE")
        print(f"{'='*80}")
        print("Enter your prompts to test the Pest & Disease Diagnostic Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location: e.g., 'ahmedabad', 'Maharashtra'")
                    print("- crop: e.g., 'wheat', 'rice', 'maize'")
                    print("- symptoms: list of symptoms observed")
                    print("- image_data: dict with image description and severity")
                    print("- voice_data: dict with voice transcription")
                    print("- environmental_data: dict with weather and soil conditions")
                    continue
                elif not prompt:
                    continue
                
                # Simple context based on prompt
                context = self._extract_context_from_prompt(prompt)
                
                await self.test_agent_with_prompt(prompt, context)
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def _extract_context_from_prompt(self, prompt: str) -> Dict[str, Any]:
        """Extract basic context from prompt"""
        context = {}
        prompt_lower = prompt.lower()
        
        # Extract location
        locations = ['ahmedabad', 'maharashtra', 'karnataka', 'tamil nadu', 'gujarat', 
                    'rajasthan', 'uttar pradesh', 'west bengal', 'bihar', 'andhra pradesh', 'haryana']
        for location in locations:
            if location in prompt_lower:
                context['farm_location'] = location.title()
                break
        
        # Extract crop
        crops = ['wheat', 'rice', 'maize', 'cotton', 'sugarcane', 'groundnut', 'soybean', 
                'barley', 'mustard', 'chickpea', 'lentil', 'potato', 'onion', 'tomato']
        for crop in crops:
            if crop in prompt_lower:
                context['crop'] = crop
                break
        
        # Extract symptoms
        symptoms = []
        symptom_keywords = ['yellow', 'brown', 'spots', 'wilting', 'insects', 'holes', 'mold', 'fungus', 'rot', 'blight']
        for keyword in symptom_keywords:
            if keyword in prompt_lower:
                symptoms.append(keyword)
        
        if symptoms:
            context['symptoms'] = symptoms
        
        # Default environmental data if not specified
        if 'environmental_data' not in context:
            context['environmental_data'] = {
                "temperature": 28,
                "humidity": 70,
                "rainfall": "normal"
            }
        
        return context


async def main():
    """Main function"""
    tester = PestDiseaseDiagnosticAgentTester()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--interactive':
            await tester.interactive_test()
        elif sys.argv[1] == '--predefined':
            await tester.run_predefined_tests()
        else:
            # Custom prompt from command line
            prompt = ' '.join(sys.argv[1:])
            context = tester._extract_context_from_prompt(prompt)
            await tester.test_agent_with_prompt(prompt, context)
    else:
        # Run predefined tests by default
        await tester.run_predefined_tests()


if __name__ == "__main__":
    asyncio.run(main())
