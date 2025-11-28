import asyncio
import logging
from day7_grocery_agent import GroceryAgent
from livekit.agents import JobContext, JobProcess

# Mock context
class MockContext:
    pass

async def test_agent():
    print("Initializing Agent...")
    agent = GroceryAgent()
    
    print("\n--- Test 1: Catalog Search ---")
    res = await agent.get_catalog_items(None, "milk")
    print(f"Search 'milk': {res}")
    assert "Milk (2%)" in res
    
    print("\n--- Test 2: Add to Cart ---")
    res = await agent.add_to_cart(None, "item_004", 2)
    print(f"Add Milk: {res}")
    assert "Added 2 x Milk (2%)" in res
    
    print("\n--- Test 3: Smart Ingredients (Manual Add) ---")
    # Simulating the agent's logic for "ingredients for sandwich" by adding items manually
    res1 = await agent.add_to_cart(None, "item_001") # Bread
    res2 = await agent.add_to_cart(None, "item_002") # Peanut Butter
    print(f"Add Bread: {res1}")
    print(f"Add PB: {res2}")
    
    print("\n--- Test 4: View Cart ---")
    res = await agent.view_cart(None)
    print(f"Cart:\n{res}")
    assert "Milk (2%)" in res
    assert "Whole Wheat Bread" in res
    
    print("\n--- Test 5: Place Order ---")
    res = await agent.place_order(None)
    print(f"Place Order: {res}")
    assert "Order placed!" in res
    
    print("\n--- Test 6: Check Status ---")
    res = await agent.get_latest_order_status(None)
    print(f"Status: {res}")
    assert "received" in res or "being_prepared" in res

    print("\n--- Test 7: History ---")
    res = await agent.get_past_orders(None)
    print(f"History:\n{res}")
    assert "Recent Orders" in res

    print("\n--- Test 8: Reorder ---")
    res = await agent.reorder_last_order(None)
    print(f"Reorder: {res}")
    assert "Added items from previous order" in res

    print("\nAll tests passed!")

if __name__ == "__main__":
    asyncio.run(test_agent())
