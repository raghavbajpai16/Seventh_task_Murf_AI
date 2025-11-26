# Day 6: Fraud Alert Voice Agent

## Overview
This agent simulates a bank fraud department calling a customer to verify a suspicious transaction.

## Setup
1. **Database**: A sample database is located at `shared-data/fraud_cases.json`.
   - It contains two users: `john_doe` and `jane_smith`.
   - You can add more cases to this file if needed.

2. **Agent Code**: The agent logic is in `backend/src/day6_fraud_agent.py`.
   - It uses `agent.py` as the entry point.

## How to Run
1. Ensure you are in the `backend` directory.
2. Run the agent:
   ```bash
   python src/agent.py dev
   ```
3. Connect to the agent using the LiveKit Playground (http://localhost:3000 or similar).

## Usage
1. **Start the Call**: The agent will introduce itself.
2. **Provide Username**: Say "My username is john_doe" (or "jane_smith").
3. **Verification**: The agent will ask a security question (e.g., "What is the name of your first pet?").
   - Answer: "Fluffy" (for John) or "Johnson" (for Jane).
4. **Transaction Review**: The agent will read the transaction details.
5. **Confirm/Deny**:
   - Say "Yes, I made that transaction" to mark it as safe.
   - Say "No, that wasn't me" to mark it as fraud.
6. **Outcome**: The agent will update the database and end the call.

## Database Updates
Check `shared-data/fraud_cases.json` after the call to see the updated `caseStatus` and `notes`.
