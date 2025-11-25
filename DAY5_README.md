# Day 5: FAQ SDR + Lead Capture Agent 🎯

## Overview

Day 5 brings a **Sales Development Representative (SDR) Voice Agent** for **Zerodha**, India's largest stock broker! This agent can:

- ✅ Answer company FAQs using intelligent keyword matching
- ✅ Capture lead information naturally during conversation
- ✅ Generate end-of-call summaries
- ✅ Store all leads in a JSON database
- ✅ Provide a professional, warm SDR experience

## 🏢 Company: Zerodha

**Why Zerodha?**
- India's largest stock broker with 1.5 crore+ active clients
- Clear pricing model (₹0 for equity delivery, ₹20 for intraday/F&O)
- Well-documented FAQ and services
- Perfect for demonstrating SDR capabilities

## 🎯 Primary Goal Completion

This implementation covers all primary goal requirements:

### ✅ 1. Company Selection
- **Company:** Zerodha (Indian fintech startup)
- **FAQ Database:** 12 comprehensive entries covering:
  - Company overview
  - Pricing (equity, mutual funds, account fees)
  - Target audience
  - Platforms and features
  - Account opening process
  - Safety and security
  - Educational resources
  - Products offered

### ✅ 2. SDR Persona
- **Name:** Priya (Indian female voice)
- **Personality:** Warm, professional, helpful
- **Behavior:**
  - Greets visitors warmly on connection
  - Asks what brought them to Zerodha
  - Focuses on understanding user needs
  - Keeps conversation natural and conversational

### ✅ 3. FAQ Answering
- **Intelligent keyword matching** to find relevant FAQ entries
- **Similarity scoring** based on keywords and question content
- Answers based on actual FAQ data (no hallucinations)
- Handles questions like:
  - "What does Zerodha do?"
  - "What's your pricing?"
  - "Do you have a free tier?"
  - "Who is this for?"
  - "How do I open an account?"

### ✅ 4. Lead Collection
Naturally collects and stores:
- **Name**
- **Company/Organization**
- **Email**
- **Role** (student, professional, trader, etc.)
- **Use Case** (what they want to use Zerodha for)
- **Team Size**
- **Timeline** (now/soon/later)
- **Questions Asked** (tracked automatically)

### ✅ 5. End-of-Call Summary
- Detects when user is done ("That's all", "Thanks", "Bye")
- Generates verbal summary of:
  - Who they are
  - What they want
  - Their timeline
- Stores complete lead data in JSON file
- Provides next steps

## 📁 Project Structure

```
ten-days-of-voice-agents-2025-main/
├── backend/
│   └── src/
│       └── day5_sdr_agent.py          # Main SDR agent
├── shared-data/
│   ├── day5_zerodha_faq.json          # FAQ database
│   └── day5_leads.json                # Captured leads (auto-created)
├── start_day5.bat                      # Windows startup script
└── DAY5_README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites

Make sure you have completed the initial setup from the main README:
- Python 3.9+ with `uv`
- Node.js 18+ with `pnpm`
- LiveKit server (`livekit-server.exe` in project root)
- Environment variables configured in `backend/.env.local`

### Running Day 5 Agent

**Option 1: Use the startup script (Recommended)**

```bash
# From project root
start_day5.bat
```

This will start:
1. LiveKit Server (dev mode)
2. Day 5 SDR Agent
3. Frontend (http://localhost:3000)

**Option 2: Manual start**

```bash
# Terminal 1 - LiveKit Server
livekit-server.exe --dev

# Terminal 2 - Backend Agent
cd backend
uv run python src/day5_sdr_agent.py dev

# Terminal 3 - Frontend
cd frontend
pnpm dev
```

### Testing the Agent

1. Open http://localhost:3000 in your browser
2. Click "Connect" to start the voice session
3. The agent (Priya) will greet you warmly
4. Try asking questions:
   - "What does Zerodha do?"
   - "What's your pricing?"
   - "Do you have a free tier?"
   - "How do I open an account?"
5. The agent will naturally ask for your details:
   - Name
   - Company
   - Email
   - Role
   - What you want to use Zerodha for
   - Team size
   - Timeline
6. When done, say "That's all" or "Thanks, bye"
7. Agent will provide a summary and save your lead

### Viewing Captured Leads

All leads are saved to `shared-data/day5_leads.json`:

```json
[
  {
    "name": "Rahul Sharma",
    "company": "TechCorp",
    "email": "rahul@techcorp.com",
    "role": "Software Engineer",
    "use_case": "Long-term investing in stocks",
    "team_size": "1",
    "timeline": "Ready to start now",
    "questions_asked": [
      "What does Zerodha do?",
      "What's your pricing?",
      "Is my money safe?"
    ],
    "timestamp": "2025-01-25T14:30:00",
    "conversation_summary": "Interested in starting equity investing..."
  }
]
```

## 🎨 Agent Features

### 1. Intelligent FAQ Search

The agent uses a keyword-based similarity scoring system:

```python
def find_relevant_faq(query: str) -> Optional[dict]:
    # Scores each FAQ entry based on:
    # - Keyword matches (weight: 2)
    # - Question word matches (weight: 1)
    # Returns best match if score >= 2
```

### 2. Natural Lead Capture

The agent uses function tools to save lead information:

```python
@function_tool
async def save_lead_field(field_name: str, field_value: str):
    # Saves: name, company, email, role, use_case, team_size, timeline
    # Stores in session state
    # Persists to JSON on call end
```

### 3. Conversation Tracking

- Automatically tracks all questions asked
- Stores conversation summary
- Timestamps each lead
- Appends to leads database

### 4. Professional SDR Behavior

- **Warm greeting:** Introduces herself as Priya from Zerodha
- **Active listening:** Asks clarifying questions
- **Concise responses:** 2-3 sentences max
- **No pressure:** Focuses on helping, not selling
- **Clear next steps:** Provides account opening link

## 🎤 Voice Configuration

**TTS Voice:** `en-IN-priya`
- Indian English female voice
- Conversational style
- Perfect for SDR persona
- Uses Murf Falcon for ultra-fast synthesis

**STT:** Deepgram Nova-2
- High accuracy
- Smart formatting
- Interim results for responsiveness

**LLM:** Groq Llama 3.3 70B
- Fast inference
- Good instruction following
- Temperature: 0.7 for natural conversation

## 📊 Sample Conversation Flow

```
Agent: Hello! Welcome to Zerodha. I'm Priya, and I'm here to help you 
       explore how Zerodha can make investing and trading easier for you. 
       It's great to connect with you today! What brought you to Zerodha today?

User:  I want to start investing in stocks.

Agent: That's wonderful! Investing in stocks is a great way to build wealth. 
       May I ask your name?

User:  I'm Rahul.

Agent: Nice to meet you, Rahul! Are you currently working, or are you a student?

User:  I'm a software engineer.

Agent: Great! And which company do you work for?

User:  TechCorp.

Agent: Perfect! Now, what's your email address so we can send you 
       information about getting started?

User:  rahul@techcorp.com

Agent: Got it! Now, Rahul, what specifically interests you about stock investing? 
       Are you looking at long-term investing, or are you interested in trading?

User:  Long-term investing.

Agent: Excellent choice! Do you have any questions about Zerodha's services 
       or pricing?

User:  What's your pricing?

Agent: Based on our FAQ: Zerodha offers the most competitive pricing in India. 
       For equity delivery trades, we charge ZERO brokerage - completely free! 
       For intraday and F&O trades, we charge a flat ₹20 or 0.03% (whichever 
       is lower) per executed order.

User:  That sounds good. I'm ready to start.

Agent: Fantastic! Are you looking to open an account right away, or would you 
       like some time to think about it?

User:  I'm ready now.

Agent: Perfect! Let me quickly recap what we discussed:

       I've been speaking with Rahul from TechCorp. You're interested in using 
       Zerodha for long-term investing, and your timeline is ready now.

       I've saved all your details, and our team will reach out to help you 
       get started. You can also visit zerodha.com/open-account to begin the 
       account opening process right away - it only takes 15 minutes!

       Thank you so much for your time today. We're excited to have you join 
       the Zerodha family!
```

## 🔧 Customization

### Change the Company

1. Create a new FAQ JSON file in `shared-data/`
2. Update the FAQ_FILE path in `day5_sdr_agent.py`
3. Modify the agent instructions to reflect the new company
4. Update the TTS voice if needed

### Add More FAQ Entries

Edit `shared-data/day5_zerodha_faq.json`:

```json
{
  "id": "new_topic",
  "question": "Your question here",
  "answer": "Detailed answer here",
  "keywords": ["keyword1", "keyword2", "keyword3"]
}
```

### Modify Lead Fields

Update the `current_lead` dictionary in `day5_sdr_agent.py`:

```python
current_lead = {
    "name": None,
    "company": None,
    "email": None,
    "role": None,
    "use_case": None,
    "team_size": None,
    "timeline": None,
    "budget": None,        # Add new field
    "questions_asked": [],
    "timestamp": None,
    "conversation_summary": None
}
```

## 🐛 Troubleshooting

### Agent doesn't greet on connection
- Check that the instructions include the greeting
- Verify the agent is using the correct initial prompt
- Check logs for any errors

### FAQ search not working
- Verify `day5_zerodha_faq.json` exists in `shared-data/`
- Check that keywords are relevant to user queries
- Adjust the similarity score threshold (currently 2)

### Leads not saving
- Check write permissions for `shared-data/` directory
- Verify the LEADS_FILE path is correct
- Check logs for save errors

### Voice not working
- Verify Murf API key is set in `.env.local`
- Check that voice `en-IN-priya` is available
- Try alternative voices: `en-US-matthew`, `en-US-alicia`

## 📝 Completion Checklist

- ✅ Agent behaves like an SDR for Zerodha
- ✅ Can answer "what do you do / who is this for / pricing basics"
- ✅ Uses FAQ content (no hallucinations)
- ✅ Politely asks for lead details
- ✅ Stores lead information in JSON
- ✅ Generates end-of-call summary
- ✅ Provides next steps

## 🎥 Recording Your Demo

1. Start the agent using `start_day5.bat`
2. Open http://localhost:3000
3. Use screen recording software (OBS, Windows Game Bar, etc.)
4. Record a conversation showing:
   - Agent greeting
   - Asking FAQ questions
   - Agent collecting lead information
   - End-of-call summary
5. Show the generated `day5_leads.json` file
6. Keep video under 2-3 minutes

## 📱 LinkedIn Post Template

```
🎯 Day 5 of the Murf AI Voice Agent Challenge - SDR Agent Complete! 

Built a fully functional Sales Development Representative voice agent for 
Zerodha (India's largest stock broker) that:

✅ Answers company FAQs intelligently
✅ Captures lead information naturally
✅ Generates end-of-call summaries
✅ Stores leads in a database

The agent uses the fastest TTS API - Murf Falcon - for ultra-responsive 
voice interactions!

Tech Stack:
🔹 LiveKit Agents for voice AI
🔹 Murf Falcon TTS (en-IN-priya voice)
🔹 Deepgram STT
🔹 Groq Llama 3.3 70B LLM
🔹 Intelligent FAQ matching
🔹 Natural lead capture

This is part of the #MurfAIVoiceAgentsChallenge where I'm building 10 
voice agents in 10 days!

#10DaysofAIVoiceAgents #VoiceAI #AIAgents #LiveKit #MurfAI

@Murf AI
```

## 🚀 Next Steps

After completing Day 5, you can:

1. **Implement Advanced Goals:**
   - Mock meeting scheduler
   - CRM-style call notes with qualification score
   - Persona-aware pitching
   - Follow-up email draft
   - Return visitor recognition

2. **Enhance FAQ Search:**
   - Use embeddings for semantic search
   - Implement RAG (Retrieval Augmented Generation)
   - Add multi-turn FAQ conversations

3. **Improve Lead Capture:**
   - Add validation for email/phone
   - Implement progressive profiling
   - Add lead scoring

4. **Integrate with CRM:**
   - Send leads to Salesforce/HubSpot
   - Trigger email workflows
   - Schedule follow-up tasks

## 📚 Resources

- [LiveKit Agents Documentation](https://docs.livekit.io/agents)
- [Murf Falcon TTS](https://murf.ai/api/docs/text-to-speech/streaming)
- [Zerodha Website](https://zerodha.com)
- [Day 5 Task](https://github.com/murf-ai/ten-days-of-voice-agents-2025/blob/main/challenges/Day%205%20Task.md)

## 🎉 Congratulations!

You've successfully completed Day 5 of the Murf AI Voice Agent Challenge! 

Your SDR agent can now:
- Have intelligent conversations about Zerodha
- Answer FAQ questions accurately
- Capture and qualify leads
- Generate professional summaries

Keep building and share your progress! 🚀

---

**Built with ❤️ using Murf Falcon - The Fastest TTS API**
