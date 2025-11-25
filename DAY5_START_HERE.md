# 🚀 Day 5 - Getting Started (5 Minutes)

## What You're About to Test

A **voice SDR agent** named **Priya** that:
- Represents Zerodha (India's largest stock broker)
- Answers questions about the company
- Captures lead information
- Generates professional summaries

---

## ⚡ Super Quick Start

### 1. Start Everything (1 command)
```bash
# From project root
start_day5.bat
```

**This opens 3 windows:**
- ✅ LiveKit Server
- ✅ Backend Agent
- ✅ Frontend

### 2. Open Browser
```
http://localhost:3000
```

### 3. Click "Connect"

### 4. Start Talking!

---

## 💬 What to Say

### First, the agent will greet you:
> "Hello! Welcome to Zerodha. I'm Priya..."

### Then try these questions:

**1. Ask about the company:**
```
"What does Zerodha do?"
```

**2. Ask about pricing:**
```
"What's your pricing?"
```

**3. Ask about account opening:**
```
"How do I open an account?"
```

### The agent will naturally ask for your info:
- Your name
- Your company
- Your email
- What you want to use Zerodha for
- Your timeline

### When done, say:
```
"That's all, thank you!"
```

The agent will summarize and save your lead!

---

## 📁 Check Your Saved Lead

After the call, open:
```
shared-data/day5_leads.json
```

You'll see all your information saved!

---

## 🎥 Record Your Demo

1. **Start screen recording**
2. **Connect to agent**
3. **Ask 2-3 questions**
4. **Provide your info**
5. **End the call**
6. **Show the saved lead file**

**Duration:** 2-3 minutes

---

## 📱 Post on LinkedIn

Use this template:

```
🎯 Day 5 Complete - SDR Voice Agent for Zerodha! 

Just built a fully functional Sales Development Representative 
voice agent using the fastest TTS API - Murf Falcon!

✅ Answers company FAQs intelligently
✅ Captures lead information naturally  
✅ Generates end-of-call summaries

Part of the #MurfAIVoiceAgentsChallenge!

#10DaysofAIVoiceAgents #VoiceAI #MurfAI

@Murf AI

[Attach your video]
```

---

## 📝 Submit the Form

After posting on LinkedIn:

**Submit here:** https://forms.gle/pV8AnocDfk1RZgyD7

---

## 🐛 Something Not Working?

### Agent doesn't start?
```bash
cd backend
uv sync
```

### FAQ not working?
```bash
cd backend
uv run python test_day5_setup.py
```

### Need help?
Check the detailed guides:
- `DAY5_README.md` - Full documentation
- `DAY5_QUICK_GUIDE.md` - Quick reference
- `DAY5_CHECKLIST.md` - Testing checklist

---

## ✅ You're Done When:

1. ✅ Agent works and greets you
2. ✅ Agent answers your questions
3. ✅ Agent captures your info
4. ✅ Lead saved to JSON
5. ✅ Video recorded
6. ✅ LinkedIn post published
7. ✅ Form submitted

---

## 🎉 That's It!

**Total Time:** ~45 minutes

**You've built a production-ready SDR agent!**

Now go test it! 🚀

---

**Questions?** Check `DAY5_README.md` for detailed docs.

**Built with ❤️ using Murf Falcon - The Fastest TTS API**
