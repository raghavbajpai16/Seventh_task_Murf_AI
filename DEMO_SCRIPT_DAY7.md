# Day 7: Grocery Ordering Agent - Demo Script

Use this script to demonstrate the capabilities of your "FreshPick" Grocery Agent.

## Part 1: Introduction & Basic Ordering
**User:** "Hi there!"
**Agent:** "Welcome back to FreshPick! How can I help you today?"
**User:** "I need to buy some milk and a dozen eggs."
**Agent:** (Should confirm adding Milk and Eggs to the cart) "I've added milk and a dozen eggs to your cart. Anything else?"

## Part 2: Smart Ingredients (The "Wow" Factor)
**User:** "Yes, I also want to make a peanut butter sandwich. Can you get me the ingredients for that?"
**Agent:** (Should infer Bread + Peanut Butter) "I've added Whole Wheat Bread and Peanut Butter to your cart for your sandwich."

## Part 3: Cart Management
**User:** "Actually, remove the eggs. And what is my total so far?"
**Agent:** (Removes eggs, lists items: Milk, Bread, Peanut Butter) "I've removed the eggs. Your cart contains... Total is [Amount]."

## Part 4: Checkout
**User:** "That looks good. Place the order."
**Agent:** "Order placed! Your Order ID is [ID]. It will be delivered shortly."

## Part 5: Advanced Features (Tracking & History)
*(Wait a few seconds)*
**User:** "Where is my order?"
**Agent:** "Your latest order is currently [Status: received/being prepared]."

**User:** "What did I order last time?"
**Agent:** (Reads back the order you just placed) "Your recent order included..."

**User:** "Great, reorder that for me."
**Agent:** "I've added items from your previous order to your cart."
