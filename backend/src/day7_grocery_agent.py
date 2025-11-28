import logging
import json
import asyncio
from pathlib import Path
from typing import Annotated, List, Dict, Any
from datetime import datetime

from livekit.agents import (
    Agent,
    JobContext,
    JobProcess,
    function_tool,
    RunContext
)

logger = logging.getLogger("grocery_agent")

# File paths
SHARED_DATA_DIR = Path(__file__).parent.parent.parent / "shared-data"
CATALOG_FILE = SHARED_DATA_DIR / "grocery_catalog.json"
ORDERS_FILE = SHARED_DATA_DIR / "grocery_orders.json"

def load_catalog() -> List[Dict[str, Any]]:
    if CATALOG_FILE.exists():
        with open(CATALOG_FILE, "r") as f:
            return json.load(f)
    return []

def load_orders() -> List[Dict[str, Any]]:
    if ORDERS_FILE.exists():
        with open(ORDERS_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_orders(orders: List[Dict[str, Any]]):
    with open(ORDERS_FILE, "w") as f:
        json.dump(orders, f, indent=2)

def get_status_from_time(timestamp_str: str) -> str:
    try:
        order_time = datetime.fromisoformat(timestamp_str)
        elapsed = (datetime.now() - order_time).total_seconds() / 60 # minutes
        
        if elapsed < 1:
            return "received"
        elif elapsed < 3:
            return "being_prepared"
        elif elapsed < 5:
            return "out_for_delivery"
        else:
            return "delivered"
    except Exception:
        return "unknown"

class GroceryAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""You are "FreshPick", a friendly and helpful grocery shopping assistant.

**YOUR GOAL:**
Help the user build a grocery cart, place orders, and track them.

**CAPABILITIES:**
1.  **Browse/Search Catalog**: Check the catalog for items.
2.  **Manage Cart**: Add/remove items, update quantities, show cart.
3.  **Smart Ingredients**: Infer items for recipes (e.g., "ingredients for pasta" -> pasta + sauce).
4.  **Place Order**: Confirm total and save order.
5.  **Track Orders**: Check status of recent orders.
6.  **History**: View past orders and reorder from them.

**CONVERSATION FLOW:**
1.  **Greeting**: "Welcome back to FreshPick! How can I help you today?"
2.  **Ordering**:
    -   User: "I need milk." -> Call `add_to_cart`.
    -   User: "Ingredients for a sandwich." -> Add bread + peanut butter.
3.  **Tracking**:
    -   User: "Where is my order?" -> Call `get_latest_order_status`.
    -   User: "Status of order ORD-123." -> Call `get_order_status`.
4.  **History/Reorder**:
    -   User: "What did I buy last time?" -> Call `get_past_orders`.
    -   User: "Order that again." -> Call `reorder_last_order`.

**GUIDELINES:**
-   **Be Friendly & Helpful**.
-   **Confirm Actions**: "Added milk.", "Order placed."
-   **Check Status**: If asked about status, check the time-based status.
"""
        )
        self.catalog = load_catalog()
        self.cart = {} 
        self.room = None

    async def publish_cart_update(self):
        if self.room:
            cart_list = []
            total = 0.0
            for entry in self.cart.values():
                subtotal = entry["item"]["price"] * entry["quantity"]
                total += subtotal
                cart_list.append({
                    "name": entry["item"]["name"],
                    "quantity": entry["quantity"],
                    "price": entry["item"]["price"],
                    "subtotal": subtotal
                })
            
            payload = json.dumps({
                "type": "cart_update", 
                "items": cart_list,
                "total": total
            })
            try:
                await self.room.local_participant.publish_data(payload, topic="cart_update")
                logger.info(f"Published cart update: {payload}")
            except Exception as e:
                logger.error(f"Failed to publish cart update: {e}")

    @function_tool
    async def get_catalog_items(
        self, 
        context: RunContext, 
        search_query: Annotated[str, "Search term (e.g., 'milk', 'bread', 'vegan')"]
    ):
        """Search for items in the grocery catalog."""
        query = search_query.lower()
        matches = []
        for item in self.catalog:
            if (query in item["name"].lower() or 
                query in item["category"].lower() or 
                query in [t.lower() for t in item["tags"]]):
                matches.append(item)
        
        if not matches:
            return "No items found matching that description."
        
        result = "Found items:\n"
        for m in matches:
            result += f"- {m['name']} (${m['price']}/{m['unit']}) [ID: {m['id']}]\n"
        return result

    @function_tool
    async def add_to_cart(
        self,
        context: RunContext,
        item_name_or_id: Annotated[str, "Name or ID of the item to add"],
        quantity: Annotated[int, "Quantity to add"] = 1
    ):
        """Add an item to the cart."""
        item_to_add = None
        # Try ID, then Exact Name, then Partial Name
        for item in self.catalog:
            if item["id"] == item_name_or_id:
                item_to_add = item
                break
        if not item_to_add:
            for item in self.catalog:
                if item["name"].lower() == item_name_or_id.lower():
                    item_to_add = item
                    break
        if not item_to_add:
            for item in self.catalog:
                if item_name_or_id.lower() in item["name"].lower():
                    item_to_add = item
                    break
        
        if not item_to_add:
            return f"Could not find item matching '{item_name_or_id}'."
        
        item_id = item_to_add["id"]
        if item_id in self.cart:
            self.cart[item_id]["quantity"] += quantity
        else:
            self.cart[item_id] = {"item": item_to_add, "quantity": quantity}
            
        asyncio.create_task(self.publish_cart_update())
        return f"Added {quantity} x {item_to_add['name']} to cart."

    @function_tool
    async def remove_from_cart(
        self,
        context: RunContext,
        item_name_or_id: Annotated[str, "Name or ID of the item to remove"]
    ):
        """Remove an item from the cart."""
        found_id = None
        for item_id, entry in self.cart.items():
            if (item_id == item_name_or_id or 
                item_name_or_id.lower() in entry["item"]["name"].lower()):
                found_id = item_id
                break
        
        if found_id:
            removed_item = self.cart.pop(found_id)
            asyncio.create_task(self.publish_cart_update())
            return f"Removed {removed_item['item']['name']} from cart."
        else:
            return "Item not found in cart."

    @function_tool
    async def view_cart(
        self, 
        context: RunContext,
        show_total: Annotated[bool, "Show total price"] = True
    ):
        """List all items currently in the cart and the total price."""
        if not self.cart:
            return "Your cart is empty."
        
        total = 0.0
        output = "Current Cart:\n"
        for entry in self.cart.values():
            item = entry["item"]
            qty = entry["quantity"]
            subtotal = item["price"] * qty
            total += subtotal
            output += f"- {qty} x {item['name']} (${item['price']}/{item['unit']}) = ${subtotal:.2f}\n"
        
        output += f"\nTotal: ${total:.2f}"
        return output

    @function_tool
    async def place_order(
        self, 
        context: RunContext,
        confirm: Annotated[bool, "Confirm the order"] = True
    ):
        """Finalize the order, save it to the database, and clear the cart."""
        if not self.cart:
            return "Cannot place an empty order."
        
        total = sum(entry["item"]["price"] * entry["quantity"] for entry in self.cart.values())
        
        order = {
            "order_id": f"ORD-{int(datetime.now().timestamp())}",
            "timestamp": datetime.now().isoformat(),
            "status": "received",
            "items": [
                {
                    "id": entry["item"]["id"],
                    "name": entry["item"]["name"],
                    "quantity": entry["quantity"],
                    "price": entry["item"]["price"],
                    "subtotal": entry["item"]["price"] * entry["quantity"]
                }
                for entry in self.cart.values()
            ],
            "total_amount": total
        }
        
        # Run file I/O in a separate thread to avoid blocking the event loop
        orders = await asyncio.to_thread(load_orders)
        orders.append(order)
        await asyncio.to_thread(save_orders, orders)
        
        self.cart = {} 
        asyncio.create_task(self.publish_cart_update())
        return f"Order placed! Order ID: {order['order_id']}. Total: ${total:.2f}."

    @function_tool
    async def get_latest_order_status(
        self, 
        context: RunContext,
        include_details: Annotated[bool, "Include item details"] = True
    ):
        """Get the status of the most recent order."""
        orders = await asyncio.to_thread(load_orders)
        if not orders:
            return "You haven't placed any orders yet."
        
        latest_order = orders[-1]
        # Update status based on time
        current_status = get_status_from_time(latest_order["timestamp"])
        
        # Persist status update if changed (optional, but good for consistency)
        if latest_order.get("status") != current_status:
            latest_order["status"] = current_status
            await asyncio.to_thread(save_orders, orders)
            
        return f"Your latest order ({latest_order['order_id']}) is currently: {current_status}."

    @function_tool
    async def get_past_orders(
        self, 
        context: RunContext,
        limit: Annotated[int, "Number of orders to show"] = 3
    ):
        """List the last 3 orders."""
        orders = await asyncio.to_thread(load_orders)
        if not orders:
            return "No past orders found."
        
        recent = orders[-3:]
        output = "Recent Orders:\n"
        for o in reversed(recent):
            status = get_status_from_time(o["timestamp"])
            output += f"- {o['order_id']} ({o['timestamp'][:10]}): {len(o['items'])} items, ${o['total_amount']:.2f} [{status}]\n"
        return output

    @function_tool
    async def reorder_last_order(
        self, 
        context: RunContext,
        confirm: Annotated[bool, "Confirm reorder"] = True
    ):
        """Add items from the last order to the current cart."""
        orders = await asyncio.to_thread(load_orders)
        if not orders:
            return "No past orders to reorder from."
        
        last_order = orders[-1]
        added_items = []
        
        for item_data in last_order["items"]:
            # Find item in catalog to ensure price/details are current
            catalog_item = next((i for i in self.catalog if i["id"] == item_data["id"]), None)
            if catalog_item:
                item_id = catalog_item["id"]
                qty = item_data["quantity"]
                
                if item_id in self.cart:
                    self.cart[item_id]["quantity"] += qty
                else:
                    self.cart[item_id] = {"item": catalog_item, "quantity": qty}
                added_items.append(f"{qty} x {catalog_item['name']}")
        
        asyncio.create_task(self.publish_cart_update())
        return f"Added items from previous order to cart: {', '.join(added_items)}."
