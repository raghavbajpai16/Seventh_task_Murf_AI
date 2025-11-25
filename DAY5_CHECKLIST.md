# Day 5 - Final Checklist ✅

## Pre-Flight Check

### 1. Files Created ✅
- [x] `backend/src/day5_sdr_agent.py` - Main SDR agent
- [x] `shared-data/day5_zerodha_faq.json` - FAQ database (12 entries)
- [x] `shared-data/day5_leads.json` - Leads storage (empty initially)
- [x] `start_day5.bat` - Startup script
- [x] `DAY5_README.md` - Full documentation
- [x] `DAY5_QUICK_GUIDE.md` - Quick reference
- [x] `DAY5_SUMMARY.md` - Implementation summary
- [x] `backend/test_day5_setup.py` - Setup verification

### 2. Environment Setup ✅
- [ ] Python 3.9+ installed
- [ ] `uv` package manager installed
- [ ] Node.js 18+ installed
- [ ] `pnpm` installed
- [ ] `livekit-server.exe` in project root
- [ ] `backend/.env.local` configured with:
  - [ ] LIVEKIT_URL
  - [ ] LIVEKIT_API_KEY
  - [ ] LIVEKIT_API_SECRET
  - [ ] MURF_API_KEY
  - [ ] DEEPGRAM_API_KEY
  - [ ] GROQ_API_KEY (if using Groq)

---

## Testing Checklist

### Step 1: Verify Setup
```bash
cd backend
uv run python test_day5_setup.py
```

**Expected Output:**
- [x] ✅ FAQ file found
- [x] ✅ Loaded 12 FAQ entries
- [x] ✅ Leads file found
- [x] ✅ All test queries matched

### Step 2: Start Services
```bash
# From project root
start_day5.bat
```

**Verify:**
- [ ] LiveKit Server window opens
- [ ] Backend Agent window opens
- [ ] Frontend window opens
- [ ] No errors in any terminal

### Step 3: Test in Browser
1. [ ] Open http://localhost:3000
2. [ ] Click "Connect" button
3. [ ] Allow microphone access
4. [ ] Hear agent greeting within 3-5 seconds

---

## Conversation Testing

### Test 1: Greeting ✅
- [ ] Agent says: "Hello! Welcome to Zerodha. I'm Priya..."
- [ ] Agent asks: "What brought you to Zerodha today?"
- [ ] Voice is clear and natural

### Test 2: FAQ Questions ✅
Ask these questions and verify answers:

**Question 1: "What does Zerodha do?"**
- [ ] Agent responds with company overview
- [ ] Mentions "India's largest stock broker"
- [ ] Mentions "1.5 crore active clients"

**Question 2: "What's your pricing?"**
- [ ] Agent mentions "ZERO brokerage for equity delivery"
- [ ] Mentions "₹20 for intraday and F&O"
- [ ] Clear and accurate

**Question 3: "Do you have a free tier?"**
- [ ] Agent mentions "₹200 one-time account opening fee"
- [ ] Mentions "ZERO brokerage for equity delivery"
- [ ] Mentions AMC details

### Test 3: Lead Capture ✅
Provide this information and verify it's captured:

**Your Name:**
- [ ] Agent asks for your name
- [ ] You provide: "[Your Name]"
- [ ] Agent acknowledges

**Company:**
- [ ] Agent asks for company
- [ ] You provide: "[Company Name]"
- [ ] Agent acknowledges

**Email:**
- [ ] Agent asks for email
- [ ] You provide: "[Your Email]"
- [ ] Agent acknowledges

**Use Case:**
- [ ] Agent asks what you want to use Zerodha for
- [ ] You provide: "Long-term investing" (or similar)
- [ ] Agent acknowledges

**Timeline:**
- [ ] Agent asks about timeline
- [ ] You provide: "Ready now" (or similar)
- [ ] Agent acknowledges

### Test 4: End of Call ✅
- [ ] Say: "That's all, thank you"
- [ ] Agent generates summary
- [ ] Agent mentions your name
- [ ] Agent mentions your use case
- [ ] Agent mentions timeline
- [ ] Agent provides next steps (zerodha.com/open-account)
- [ ] Agent thanks you warmly

### Test 5: Verify Lead Saved ✅
1. [ ] Open `shared-data/day5_leads.json`
2. [ ] Verify your lead is saved
3. [ ] Check all fields are present:
   - [ ] name
   - [ ] company
   - [ ] email
   - [ ] use_case
   - [ ] timeline
   - [ ] questions_asked (array)
   - [ ] timestamp
   - [ ] conversation_summary

---

## Recording Checklist

### Preparation
- [ ] Screen recording software ready (OBS, Game Bar, etc.)
- [ ] Audio input working (microphone)
- [ ] Browser window sized appropriately
- [ ] Close unnecessary tabs/windows
- [ ] Test recording audio/video quality

### Recording Script (2-3 minutes)

**Scene 1: Opening (10 seconds)**
- [ ] Show browser at http://localhost:3000
- [ ] Click "Connect"
- [ ] Wait for agent greeting

**Scene 2: FAQ Questions (60 seconds)**
- [ ] Ask: "What does Zerodha do?"
- [ ] Wait for answer
- [ ] Ask: "What's your pricing?"
- [ ] Wait for answer
- [ ] Ask: "How do I open an account?"
- [ ] Wait for answer

**Scene 3: Lead Capture (60 seconds)**
- [ ] Provide your name
- [ ] Provide your company
- [ ] Provide your email
- [ ] Provide your use case
- [ ] Provide your timeline

**Scene 4: Closing (20 seconds)**
- [ ] Say: "That's all, thank you"
- [ ] Listen to agent's summary
- [ ] Agent provides next steps

**Scene 5: Show Saved Lead (10 seconds)**
- [ ] Open `shared-data/day5_leads.json`
- [ ] Show the saved lead data
- [ ] Highlight key fields

### Video Quality Check
- [ ] Video is clear and readable
- [ ] Audio is clear (both you and agent)
- [ ] Duration is 2-3 minutes
- [ ] All key features demonstrated
- [ ] No sensitive information visible

---

## LinkedIn Post Checklist

### Content Requirements
- [ ] Mention "Day 5" of the challenge
- [ ] Describe what you built (SDR agent for Zerodha)
- [ ] List key features:
  - [ ] FAQ answering
  - [ ] Lead capture
  - [ ] End-of-call summary
- [ ] Mention "Murf Falcon - fastest TTS API"
- [ ] Include tech stack (LiveKit, Murf, Deepgram, Groq)
- [ ] Use hashtag: #MurfAIVoiceAgentsChallenge
- [ ] Use hashtag: #10DaysofAIVoiceAgents
- [ ] Tag: @Murf AI
- [ ] Attach your demo video
- [ ] Post before 9 PM IST

### Post Template (Copy & Customize)
```
🎯 Day 5 Complete - SDR Voice Agent for Zerodha! 

Just built a fully functional Sales Development Representative voice agent that:

✅ Answers company FAQs intelligently
✅ Captures lead information naturally  
✅ Generates end-of-call summaries
✅ Stores everything in a database

The agent represents Zerodha (India's largest stock broker) and uses the fastest TTS API - Murf Falcon - for ultra-responsive voice interactions!

Tech Stack:
🔹 LiveKit Agents
🔹 Murf Falcon TTS (en-IN-priya)
🔹 Deepgram STT
🔹 Groq Llama 3.3 70B
🔹 Intelligent FAQ matching
🔹 Natural lead capture

Part of the #MurfAIVoiceAgentsChallenge - building 10 voice agents in 10 days!

#10DaysofAIVoiceAgents #VoiceAI #AIAgents #LiveKit #MurfAI

@Murf AI

[Attach your video here]
```

---

## Form Submission Checklist

### Submit at: https://forms.gle/pV8AnocDfk1RZgyD7

Before submitting:
- [ ] LinkedIn post is live
- [ ] Video is attached to post
- [ ] All hashtags included
- [ ] Murf AI tagged
- [ ] Copy LinkedIn post URL
- [ ] Have GitHub repo URL ready (if applicable)

### Form Fields (Prepare These)
- [ ] Your name
- [ ] Email
- [ ] LinkedIn post URL
- [ ] GitHub repo URL (optional)
- [ ] Day number (5)
- [ ] Brief description of what you built

---

## Troubleshooting

### Issue: Agent doesn't start
**Check:**
- [ ] All dependencies installed: `cd backend && uv sync`
- [ ] .env.local has all API keys
- [ ] livekit-server.exe exists in root
- [ ] No other process using port 7880

**Fix:**
```bash
# Kill any existing processes
taskkill /F /IM livekit-server.exe
taskkill /F /IM python.exe

# Restart
start_day5.bat
```

### Issue: FAQ not working
**Check:**
- [ ] `day5_zerodha_faq.json` exists in `shared-data/`
- [ ] JSON is valid (run test_day5_setup.py)
- [ ] FAQ file has 12 entries

**Fix:**
```bash
cd backend
uv run python test_day5_setup.py
```

### Issue: Leads not saving
**Check:**
- [ ] `shared-data/` directory exists
- [ ] `day5_leads.json` exists (even if empty: `[]`)
- [ ] Write permissions on directory
- [ ] Check backend logs for errors

**Fix:**
```bash
# Create leads file if missing
echo [] > shared-data/day5_leads.json
```

### Issue: Voice not working
**Check:**
- [ ] MURF_API_KEY in .env.local
- [ ] Internet connection active
- [ ] Browser has microphone permissions
- [ ] Speakers/headphones working

**Fix:**
- Try refreshing browser
- Check browser console for errors
- Verify API key is valid

### Issue: Agent doesn't greet
**Check:**
- [ ] Agent instructions include greeting
- [ ] No errors in backend terminal
- [ ] Connection established (check frontend)

**Fix:**
- Restart backend agent
- Check backend logs for errors
- Verify LLM is responding

---

## Success Criteria

✅ **Day 5 is complete when:**

1. [ ] Agent starts without errors
2. [ ] Agent greets you warmly on connection
3. [ ] Agent answers at least 3 FAQ questions correctly
4. [ ] Agent captures your lead information (name, email, etc.)
5. [ ] Agent generates end-of-call summary
6. [ ] Lead is saved to `day5_leads.json`
7. [ ] Demo video recorded (2-3 min)
8. [ ] LinkedIn post published with:
   - [ ] Video attached
   - [ ] Required hashtags
   - [ ] Murf AI tagged
   - [ ] Posted before 9 PM IST
9. [ ] Form submitted at https://forms.gle/pV8AnocDfk1RZgyD7

---

## Optional Enhancements (After Completion)

If you have extra time, consider adding:

### Advanced Goal 1: Meeting Scheduler
- [ ] Create mock calendar data
- [ ] Add meeting booking tool
- [ ] Confirm bookings verbally

### Advanced Goal 2: CRM Notes
- [ ] Extract pain points from conversation
- [ ] Generate qualification score (0-100)
- [ ] Detect decision maker vs influencer

### Advanced Goal 3: Persona-Aware Pitching
- [ ] Detect user persona (developer, PM, founder)
- [ ] Tailor pitch based on persona
- [ ] Use persona-specific examples

### Advanced Goal 4: Follow-Up Email
- [ ] Generate email subject line
- [ ] Draft email body (2-3 paragraphs)
- [ ] Include clear CTA

### Advanced Goal 5: Return Visitor
- [ ] Store session data
- [ ] Recognize returning visitors
- [ ] Skip already-known questions

---

## Final Notes

### Time Estimate
- Setup verification: 5 minutes
- Testing agent: 10 minutes
- Recording video: 15 minutes
- LinkedIn post: 10 minutes
- Form submission: 5 minutes
**Total: ~45 minutes**

### Tips for Success
1. **Test thoroughly** before recording
2. **Practice your script** for the video
3. **Keep video short** (2-3 min max)
4. **Show personality** in your LinkedIn post
5. **Post early** (don't wait until 9 PM)

### Resources
- [Full Documentation](./DAY5_README.md)
- [Quick Guide](./DAY5_QUICK_GUIDE.md)
- [Implementation Summary](./DAY5_SUMMARY.md)
- [Day 5 Task](https://github.com/murf-ai/ten-days-of-voice-agents-2025/blob/main/challenges/Day%205%20Task.md)

---

## 🎉 You're Ready!

Everything is set up and ready to go. Just follow this checklist step by step, and you'll complete Day 5 successfully!

**Good luck! 🚀**

---

**Built with ❤️ using Murf Falcon - The Fastest TTS API**
