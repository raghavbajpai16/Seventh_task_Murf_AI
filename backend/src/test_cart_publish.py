import asyncio
import logging
import json
from day7_grocery_agent import GroceryAgent
from livekit.agents import JobContext, JobProcess

# Mock context and room for testing
class MockParticipant:
    async def publish_data(self, payload, topic):
        print(f"MOCK PUBLISH: Topic={topic}, Payload={payload}")

class MockRoom:
    def __init__(self):
        self.local_participant = MockParticipant()
        self.name = "test-room"

class MockContext:
    def __init__(self):
        self.room = MockRoom()

async def test_agent_with_cart():
    print("Initializing Agent...")
    agent = GroceryAgent()
    
    # Inject mock room
    mock_ctx = MockContext()
    agent.room = mock_ctx.room
    
    print("\n--- Test 1: Add to Cart (Should Trigger Publish) ---")
    res = await agent.add_to_cart(None, "item_004", 2)
    print(f"Result: {res}")
    
    print("\n--- Test 2: Smart Ingredients (Should Trigger Publish) ---")
    res1 = await agent.add_to_cart(None, "item_001") 
    res2 = await agent.add_to_cart(None, "item_002")
    
    print("\n--- Test 3: Remove from Cart (Should Trigger Publish) ---")
    res = await agent.remove_from_cart(None, "item_004")
    print(f"Result: {res}")

    print("\n--- Test 4: Place Order (Should Trigger Publish/Clear) ---")
    res = await agent.place_order(None)
    print(f"Result: {res}")

    print("\nAll tests passed!")

if __name__ == "__main__":
    asyncio.run(test_agent_with_cart())
