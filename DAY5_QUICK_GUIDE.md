# Day 5 Quick Reference Guide 🚀

## 🎯 Agent Overview
**Name:** Priya  
**Company:** Zerodha (India's largest stock broker)  
**Role:** Sales Development Representative (SDR)  
**Voice:** en-IN-priya (Indian English female)

---

## 📋 What the Agent Does

### ✅ Answers FAQ Questions
- Company overview
- Pricing details
- Account opening
- Platform features
- Safety & security
- Educational resources

### ✅ Captures Lead Information
- Name
- Company
- Email
- Role
- Use case
- Team size
- Timeline

### ✅ Generates Summaries
- Verbal recap at end of call
- Saves to JSON database
- Tracks all questions asked

---

## 🎬 Quick Start

### 1. Start the Agent
```bash
# From project root
start_day5.bat
```

### 2. Open Browser
```
http://localhost:3000
```

### 3. Click "Connect"

### 4. Start Talking!

---

## 💬 Sample Questions to Ask

### About the Company
- "What does Zerodha do?"
- "Tell me about Zerodha"
- "What's your company about?"

### Pricing
- "What's your pricing?"
- "How much does it cost?"
- "Do you have a free tier?"
- "What are your charges?"

### Account Opening
- "How do I open an account?"
- "What's the signup process?"
- "How long does it take to open an account?"

### Features
- "What platforms do you offer?"
- "Do you have a mobile app?"
- "What can I trade?"

### Safety
- "Is my money safe?"
- "Are you regulated?"
- "How secure is Zerodha?"

### Education
- "Do you provide training?"
- "How can I learn about trading?"
- "Do you have educational resources?"

---

## 🎯 Expected Conversation Flow

### Phase 1: Greeting (Auto)
```
Agent: Hello! Welcome to Zerodha. I'm Priya, and I'm here to help you 
       explore how Zerodha can make investing and trading easier for you.
       What brought you to Zerodha today?
```

### Phase 2: Discovery
- Agent asks about your needs
- You ask questions about Zerodha
- Agent answers using FAQ database

### Phase 3: Lead Capture
Agent naturally asks for:
1. Your name
2. Company/organization
3. Email
4. Role (student, professional, etc.)
5. What you want to use Zerodha for
6. Team size (if applicable)
7. Timeline (now/soon/later)

### Phase 4: Closing
When you say "That's all" or "Thanks, bye":
- Agent provides verbal summary
- Saves your lead to database
- Offers next steps

---

## 📊 Lead Data Location

All captured leads are saved to:
```
shared-data/day5_leads.json
```

Each lead includes:
- All captured fields
- Questions asked during conversation
- Timestamp
- Conversation summary

---

## 🎥 Recording Your Demo

### What to Show:
1. ✅ Agent greeting
2. ✅ Ask 2-3 FAQ questions
3. ✅ Agent collecting your information
4. ✅ End-of-call summary
5. ✅ Show the `day5_leads.json` file

### Keep it Short:
- 2-3 minutes max
- Focus on key features
- Show the lead capture working

### Screen Recording Tools:
- **Windows:** Xbox Game Bar (Win + G)
- **OBS Studio:** Free, professional
- **ShareX:** Free, lightweight

---

## 🐛 Quick Troubleshooting

### Agent doesn't respond
- Check all 3 services are running
- Verify microphone permissions
- Check browser console for errors

### FAQ not working
- Verify `day5_zerodha_faq.json` exists
- Check file has 12 entries
- Run `test_day5_setup.py` to verify

### Leads not saving
- Check `shared-data/` directory exists
- Verify write permissions
- Check backend logs for errors

### Voice issues
- Verify MURF_API_KEY in .env.local
- Check internet connection
- Try refreshing the page

---

## 📱 LinkedIn Post Checklist

Before posting, make sure you:
- ✅ Recorded a demo video (2-3 min)
- ✅ Showed the agent working
- ✅ Displayed the leads.json file
- ✅ Mentioned "Murf Falcon - fastest TTS API"
- ✅ Used hashtags: #MurfAIVoiceAgentsChallenge #10DaysofAIVoiceAgents
- ✅ Tagged @Murf AI
- ✅ Described what you built

---

## 🎨 Customization Ideas

### Change the Company
1. Create new FAQ JSON
2. Update FAQ_FILE path
3. Modify agent instructions
4. Change company name in prompts

### Add More Questions
Edit `day5_zerodha_faq.json`:
```json
{
  "id": "new_topic",
  "question": "Your question",
  "answer": "Your answer",
  "keywords": ["key1", "key2"]
}
```

### Modify Lead Fields
Edit `current_lead` in `day5_sdr_agent.py`

### Change Voice
Options:
- `en-IN-priya` (Indian female)
- `en-US-matthew` (US male)
- `en-US-alicia` (US female)
- `en-GB-oliver` (British male)

---

## 📚 Key Files

| File | Purpose |
|------|---------|
| `backend/src/day5_sdr_agent.py` | Main agent code |
| `shared-data/day5_zerodha_faq.json` | FAQ database |
| `shared-data/day5_leads.json` | Captured leads |
| `start_day5.bat` | Startup script |
| `DAY5_README.md` | Full documentation |

---

## ✨ Success Criteria

You've completed Day 5 if:
- ✅ Agent greets you warmly
- ✅ Answers FAQ questions correctly
- ✅ Captures your lead information
- ✅ Generates end-of-call summary
- ✅ Saves lead to JSON file
- ✅ Video recorded and posted on LinkedIn

---

## 🚀 Next Steps

After Day 5, you can:
1. Implement advanced goals (meeting scheduler, CRM notes, etc.)
2. Enhance FAQ search with embeddings
3. Add lead validation
4. Integrate with real CRM
5. Build for a different company

---

## 💡 Pro Tips

1. **Natural Conversation:** Don't rush - let the agent ask questions naturally
2. **Test Thoroughly:** Try different FAQ questions to see the matching
3. **Check Logs:** Backend terminal shows what's happening
4. **Multiple Tests:** Run multiple sessions to build up leads database
5. **Show Personality:** The agent is warm and friendly - embrace it!

---

**Built with ❤️ using Murf Falcon - The Fastest TTS API**

🔗 [Full Documentation](./DAY5_README.md)
