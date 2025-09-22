#!/usr/bin/env python3
"""
Test script for SuperAgent functionality
Demonstrates how the SuperAgent processes user queries
"""

import asyncio
import json
from datetime import datetime

from core.super_agent import super_agent


async def test_super_agent():
    """Test the SuperAgent with various agricultural queries"""
    
    print("🌾 FarmXpert SuperAgent Test")
    print("=" * 50)
    
    # Test queries
    test_queries = [
        {
            "query": "What crops should I plant in my 5-acre farm in ahmedabad during the kharif season?",
            "context": {
                "farm_location": "ahmedabad",
                "farm_size": "5 acres",
                "soil_data": {
                    "ph": 7.2,
                    "nitrogen": 45,
                    "phosphorus": 25,
                    "potassium": 180,
                    "organic_matter": 1.2
                }
            }
        },
        {
            "query": "My wheat crop is showing yellow leaves and brown spots. What's wrong and how can I fix it?",
            "context": {
                "farm_location": "Haryana",
                "crop": "wheat",
                "growth_stage": "tillering",
                "symptoms": ["yellow_leaves", "brown_spots"]
            }
        },
        {
            "query": "What are the current market prices for rice in Andhra Pradesh?",
            "context": {
                "farm_location": "Andhra Pradesh",
                "crop": "rice"
            }
        }
    ]
    
    for i, test_case in enumerate(test_queries, 1):
        print(f"\n📝 Test Case {i}: {test_case['query'][:60]}...")
        print("-" * 50)
        
        try:
            # Process query through SuperAgent
            result = await super_agent.process_query(
                query=test_case["query"],
                context=test_case["context"],
                session_id=f"test_session_{i}"
            )
            
            # Display results
            print(f"✅ Success: {result.success}")
            print(f"⏱️  Execution Time: {result.execution_time:.2f}s")
            print(f"🤖 Agents Used: {len(result.agent_responses)}")
            
            if result.agent_responses:
                print("📊 Agent Results:")
                for agent_resp in result.agent_responses:
                    status = "✅" if agent_resp.success else "❌"
                    print(f"  {status} {agent_resp.agent_name}: {agent_resp.execution_time:.2f}s")
                    if not agent_resp.success:
                        print(f"    Error: {agent_resp.error}")
            
            print(f"\n💬 Response:")
            print(f"{result.response[:200]}...")
            
            if result.recommendations:
                print(f"\n💡 Recommendations:")
                for rec in result.recommendations[:3]:
                    print(f"  • {rec}")
            
            if result.warnings:
                print(f"\n⚠️  Warnings:")
                for warning in result.warnings[:3]:
                    print(f"  • {warning}")
                    
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("\n" + "=" * 50)
    
    # Test agent information
    print("\n🔍 Available Agents:")
    print("-" * 30)
    for agent_key, agent_info in super_agent.available_agents.items():
        print(f"• {agent_info['name']} ({agent_key})")
        print(f"  Category: {agent_info['category']}")
        print(f"  Tools: {', '.join(agent_info.get('tools', []))}")
        print()
    
    # Test tools information
    print("🛠️  Available Tools:")
    print("-" * 30)
    for tool_name, tool_instance in super_agent.tools.items():
        methods = [method for method in dir(tool_instance) 
                  if not method.startswith('_') and callable(getattr(tool_instance, method))]
        print(f"• {tool_name}: {len(methods)} methods")
        print(f"  Methods: {', '.join(methods[:3])}{'...' if len(methods) > 3 else ''}")
        print()


async def test_agent_selection():
    """Test agent selection with different query types"""
    
    print("\n🎯 Testing Agent Selection")
    print("=" * 50)
    
    test_queries = [
        "What crops should I plant?",
        "My plants have yellow leaves",
        "What's the weather forecast?",
        "How much fertilizer do I need?",
        "What are the market prices?",
        "Help me plan my irrigation schedule"
    ]
    
    for query in test_queries:
        try:
            selected_agents = await super_agent._select_agents_with_gemini(query, {})
            print(f"Query: '{query}'")
            print(f"Selected agents: {selected_agents}")
            print()
        except Exception as e:
            print(f"Query: '{query}' - Error: {e}")
            print()


if __name__ == "__main__":
    print("Starting SuperAgent tests...")
    asyncio.run(test_super_agent())
    asyncio.run(test_agent_selection())
    print("\n✅ Tests completed!")
