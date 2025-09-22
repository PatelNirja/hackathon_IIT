#!/usr/bin/env python3
"""
Test script for FarmXpert streaming implementation
Tests the streaming API endpoint and performance improvements
"""

import asyncio
import aiohttp
import json
import time
from typing import List, Dict, Any


class StreamingTester:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def test_streaming_endpoint(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the streaming endpoint"""
        url = f"{self.base_url}/api/super-agent/query/stream"
        
        payload = {
            "query": query,
            "context": context or {
                "farm_location": "Ahmedabad, India",
                "farm_size": "5 acres",
                "current_season": "Kharif"
            },
            "session_id": f"test_{int(time.time())}"
        }
        
        start_time = time.time()
        chunks = []
        response_time = 0
        first_chunk_time = 0
        
        try:
            async with self.session.post(url, json=payload) as response:
                if response.status != 200:
                    return {
                        "success": False,
                        "error": f"HTTP {response.status}",
                        "response_time": 0
                    }
                
                async for line in response.content:
                    line = line.decode('utf-8').strip()
                    if line.startswith('data: '):
                        try:
                            data = json.loads(line[6:])
                            
                            if data.get('type') == 'chunk':
                                if first_chunk_time == 0:
                                    first_chunk_time = time.time() - start_time
                                chunks.append(data.get('content', ''))
                            
                            elif data.get('type') == 'complete':
                                response_time = time.time() - start_time
                                break
                            
                            elif data.get('type') == 'error':
                                return {
                                    "success": False,
                                    "error": data.get('error', 'Unknown error'),
                                    "response_time": time.time() - start_time
                                }
                        
                        except json.JSONDecodeError:
                            continue
            
            full_response = ''.join(chunks)
            
            return {
                "success": True,
                "response": full_response,
                "response_time": response_time,
                "first_chunk_time": first_chunk_time,
                "chunk_count": len(chunks),
                "response_length": len(full_response)
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "response_time": time.time() - start_time
            }
    
    async def test_non_streaming_endpoint(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the non-streaming endpoint for comparison"""
        url = f"{self.base_url}/api/super-agent/query"
        
        payload = {
            "query": query,
            "context": context or {
                "farm_location": "Ahmedabad, India",
                "farm_size": "5 acres",
                "current_season": "Kharif"
            },
            "session_id": f"test_{int(time.time())}"
        }
        
        start_time = time.time()
        
        try:
            async with self.session.post(url, json=payload) as response:
                if response.status != 200:
                    return {
                        "success": False,
                        "error": f"HTTP {response.status}",
                        "response_time": 0
                    }
                
                data = await response.json()
                response_time = time.time() - start_time
                
                return {
                    "success": True,
                    "response": data.get('response', ''),
                    "response_time": response_time,
                    "response_length": len(data.get('response', ''))
                }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "response_time": time.time() - start_time
            }
    
    async def run_performance_test(self, queries: List[str], iterations: int = 3) -> Dict[str, Any]:
        """Run performance tests comparing streaming vs non-streaming"""
        results = {
            "streaming": [],
            "non_streaming": [],
            "comparison": {}
        }
        
        print(f"Running performance test with {len(queries)} queries, {iterations} iterations each...")
        
        for i, query in enumerate(queries):
            print(f"\nTesting query {i+1}: {query[:50]}...")
            
            # Test streaming
            streaming_times = []
            for j in range(iterations):
                print(f"  Streaming iteration {j+1}/{iterations}...")
                result = await self.test_streaming_endpoint(query)
                if result["success"]:
                    streaming_times.append(result["response_time"])
                    print(f"    Response time: {result['response_time']:.2f}s, First chunk: {result.get('first_chunk_time', 0):.2f}s")
                else:
                    print(f"    Error: {result['error']}")
            
            # Test non-streaming
            non_streaming_times = []
            for j in range(iterations):
                print(f"  Non-streaming iteration {j+1}/{iterations}...")
                result = await self.test_non_streaming_endpoint(query)
                if result["success"]:
                    non_streaming_times.append(result["response_time"])
                    print(f"    Response time: {result['response_time']:.2f}s")
                else:
                    print(f"    Error: {result['error']}")
            
            results["streaming"].extend(streaming_times)
            results["non_streaming"].extend(non_streaming_times)
        
        # Calculate comparison metrics
        if results["streaming"] and results["non_streaming"]:
            avg_streaming = sum(results["streaming"]) / len(results["streaming"])
            avg_non_streaming = sum(results["non_streaming"]) / len(results["non_streaming"])
            
            results["comparison"] = {
                "avg_streaming_time": avg_streaming,
                "avg_non_streaming_time": avg_non_streaming,
                "improvement_percentage": ((avg_non_streaming - avg_streaming) / avg_non_streaming) * 100,
                "total_tests": len(results["streaming"]) + len(results["non_streaming"])
            }
        
        return results


async def main():
    """Main test function"""
    test_queries = [
        "What crops should I plant this season?",
        "How can I improve my soil health?",
        "What's the weather forecast for my area?",
        "How much fertilizer do I need for tomatoes?",
        "What are the best irrigation practices?"
    ]
    
    async with StreamingTester() as tester:
        print("FarmXpert Streaming Performance Test")
        print("=" * 50)
        
        # Test individual streaming query
        print("\n1. Testing single streaming query...")
        result = await tester.test_streaming_endpoint(test_queries[0])
        if result["success"]:
            print(f"✅ Streaming test passed!")
            print(f"   Response time: {result['response_time']:.2f}s")
            print(f"   First chunk time: {result.get('first_chunk_time', 0):.2f}s")
            print(f"   Response length: {result['response_length']} characters")
            print(f"   Chunk count: {result['chunk_count']}")
        else:
            print(f"❌ Streaming test failed: {result['error']}")
        
        # Run performance comparison
        print("\n2. Running performance comparison...")
        performance_results = await tester.run_performance_test(test_queries[:3], iterations=2)
        
        if performance_results["comparison"]:
            comp = performance_results["comparison"]
            print(f"\n📊 Performance Results:")
            print(f"   Average streaming time: {comp['avg_streaming_time']:.2f}s")
            print(f"   Average non-streaming time: {comp['avg_non_streaming_time']:.2f}s")
            print(f"   Performance improvement: {comp['improvement_percentage']:.1f}%")
            print(f"   Total tests run: {comp['total_tests']}")
        
        print("\n✅ Test completed!")


if __name__ == "__main__":
    asyncio.run(main())
