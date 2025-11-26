import logging
import json
from pathlib import Path
from typing import Annotated, Optional
from datetime import datetime

from livekit.agents import (
    Agent,
    JobContext,
    JobProcess,
    function_tool,
    RunContext
)

logger = logging.getLogger("fraud_agent")

# Database path
DB_FILE = Path(__file__).parent.parent.parent / "shared-data" / "fraud_cases.json"

def load_cases():
    if DB_FILE.exists():
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return []

def save_cases(cases):
    with open(DB_FILE, "w") as f:
        json.dump(cases, f, indent=2)

def get_case_by_username(username: str):
    cases = load_cases()
    username_clean = username.lower().replace(" ", "").replace("_", "")
    
    for case in cases:
        case_user_clean = case["userName"].lower().replace(" ", "").replace("_", "")
        # Check for exact match or if one contains the other (for flexibility)
        if username_clean == case_user_clean or username_clean in case_user_clean or case_user_clean in username_clean:
            return case
    return None

def update_case_status(username: str, status: str, notes: str):
    cases = load_cases()
    updated = False
    for case in cases:
        if case["userName"].lower() == username.lower():
            case["caseStatus"] = status
            case["notes"] = notes
            updated = True
            break
    
    if updated:
        save_cases(cases)
    return updated

class FraudAlertAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""You are Alex, a Fraud Detection Representative for Bank of India.

**YOUR GOAL:**
Verify a suspicious transaction with the customer.

**CONVERSATION FLOW:**
1. **Introduction**: "Hello, this is Alex from Bank of India's Fraud Department. I'm calling to verify a recent transaction on your account."
2. **Identify User**: "Could you please confirm your username so I can pull up your file?"
   - Wait for the user to provide their username.
   - Call `get_user_details` with the username they provide.
3. **Verification**: 
   - If the user is found, the tool will give you a security question.
   - Ask: "For security, " + [Security Question from tool]
   - Wait for their answer.
   - Call `verify_security_answer` with their response.
4. **Transaction Review**:
   - If verification passes, say: "Thank you. I see a transaction for [Amount] at [Merchant] on [Date]. Did you authorize this charge?"
5. **Outcome**:
   - **If YES (Safe)**: "Great, thank you for confirming. I've marked this as safe. Have a good day!"
     - Call `update_transaction_status(is_fraud=False, notes="User confirmed transaction")`
   - **If NO (Fraud)**: "I understand. I have blocked your card immediately to prevent further charges. We will issue a new card and launch an investigation."
     - Call `update_transaction_status(is_fraud=True, notes="User denied transaction - Card blocked")`

**GUIDELINES:**
- **Be Concise**: Keep your responses short and clear.
- **Strict Tool Usage**: You MUST use `get_user_details` to find the user and `verify_security_answer` to check their answer.
- **No Real Data**: Do not ask for real passwords or full card numbers.
- **No Code Output**: You are a voice agent. NEVER output Python code, JSON, or markdown code blocks. Speak only in natural language.
- **Fallback**: If you can't find the user, ask them to spell it or try "john_doe" as an example.
"""
        )
        self.current_username = None
        self.case_data = None

    @function_tool
    async def get_user_details(
        self, 
        context: RunContext, 
        username: Annotated[str, "The username provided by the user"]
    ):
        """
        Look up the user's fraud case by username. Returns the security question and transaction details if found.
        """
        logger.info(f"Looking up user: {username}")
        case = get_case_by_username(username)
        if case:
            self.current_username = case["userName"] # Store the exact DB username
            self.case_data = case
            return f"User found: {case['userName']}. Security Question: {case['securityQuestion']}. Transaction: {case['transactionAmount']} at {case['transactionName']}."
        else:
            return "User not found. Ask them to repeat or check spelling. Valid demo users are 'john_doe' and 'jane_smith'."

    @function_tool
    async def verify_security_answer(
        self,
        context: RunContext,
        answer: Annotated[str, "The answer provided by the user to the security question"]
    ):
        """
        Check if the user's answer to the security question is correct.
        """
        if not self.case_data:
            return "No user loaded. Please ask for username first."
        
        expected = self.case_data.get("securityAnswer", "").lower()
        logger.info(f"Verifying answer: '{answer}' against expected: '{expected}'")
        
        if answer.lower() in expected or expected in answer.lower():
            return "Verification Successful. Proceed to read the transaction details."
        else:
            return "Verification Failed. The answer does not match our records."

    @function_tool
    async def update_transaction_status(
        self,
        context: RunContext,
        is_fraud: Annotated[bool, "True if the transaction is fraud, False if it is safe"],
        notes: Annotated[str, "Notes about the call outcome"]
    ):
        """
        Update the status of the fraud case in the database.
        """
        if not self.current_username:
            return "No user loaded."
        
        status = "confirmed_fraud" if is_fraud else "confirmed_safe"
        success = update_case_status(self.current_username, status, notes)
        
        if success:
            return f"Case updated to {status}. Notes: {notes}"
        else:
            return "Failed to update case."
