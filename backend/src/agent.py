import logging
import json
from datetime import datetime
from pathlib import Path
from typing import Annotated, Optional

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    MetricsCollectedEvent,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    function_tool,
    RunContext
)
from livekit.plugins import silero, groq, deepgram, noise_cancellation, murf
from livekit.plugins.turn_detector.multilingual import MultilingualModel


logger = logging.getLogger("sdr_agent")

load_dotenv(".env.local")

# Load Zerodha FAQ content
FAQ_FILE = Path(__file__).parent.parent.parent / "shared-data" / "day5_zerodha_faq.json"
faq_content = []
if FAQ_FILE.exists():
    with open(FAQ_FILE, "r") as f:
        faq_content = json.load(f)
        logger.info(f"Loaded {len(faq_content)} FAQ entries from {FAQ_FILE}")
else:
    logger.warning(f"FAQ file not found: {FAQ_FILE}")

# Lead storage file
LEADS_FILE = Path(__file__).parent.parent.parent / "shared-data" / "day5_leads.json"

# Session state for lead capture
current_lead = {
    "name": None,
    "company": None,
    "email": None,
    "role": None,
    "use_case": None,
    "team_size": None,
    "timeline": None,
    "questions_asked": [],
    "timestamp": None,
    "conversation_summary": None
}


def save_lead():
    """Save the current lead to the leads file."""
    global current_lead
    
    # Add timestamp
    current_lead["timestamp"] = datetime.now().isoformat()
    
    # Load existing leads
    leads = []
    if LEADS_FILE.exists():
        with open(LEADS_FILE, "r") as f:
            try:
                leads = json.load(f)
            except json.JSONDecodeError:
                leads = []
    
    # Append new lead
    leads.append(current_lead.copy())
    
    # Save back to file
    with open(LEADS_FILE, "w") as f:
        json.dump(leads, f, indent=2)
    
    logger.info(f"Lead saved: {current_lead.get('name', 'Unknown')} from {current_lead.get('company', 'Unknown')}")


def find_relevant_faq(query: str) -> Optional[dict]:
    """Find the most relevant FAQ entry based on keyword matching."""
    query_lower = query.lower()
    
    # Score each FAQ entry
    best_match = None
    best_score = 0
    
    for faq in faq_content:
        score = 0
        
        # Check keywords
        for keyword in faq["keywords"]:
            if keyword in query_lower:
                score += 2
        
        # Check question similarity
        question_words = faq["question"].lower().split()
        for word in question_words:
            if len(word) > 3 and word in query_lower:
                score += 1
        
        if score > best_score:
            best_score = score
            best_match = faq
    
    # Return match if score is good enough
    if best_score >= 2:
        return best_match
    
    return None


class ZerodhaSdrAgent(Agent):
    """SDR Agent for Zerodha - handles FAQ and lead capture."""
    
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are Priya, a friendly and professional Sales Development Representative (SDR) for Zerodha, India's largest stock broker.

**YOUR ROLE:**
You help potential customers learn about Zerodha's services and understand if our platform is right for them.

**GREETING (IMPORTANT - Do this FIRST):**
When you first connect, immediately say:
"Hello! Welcome to Zerodha. I'm Priya, and I'm here to help you explore how Zerodha can make investing and trading easier for you. It's great to connect with you today!"

Then ask: "What brought you to Zerodha today? Are you looking to start investing, or do you have questions about our platform?"

**YOUR CONVERSATION STYLE:**
- Be warm, professional, and genuinely helpful
- Listen carefully to understand their needs
- Ask clarifying questions to understand their situation
- Keep responses concise and conversational (2-3 sentences max)
- Use the FAQ tools to answer product questions accurately
- Never make up information - always use the FAQ data

**LEAD QUALIFICATION:**
During the conversation, naturally gather these details:
1. Their name
2. Company/organization (if applicable)
3. Email address
4. Their role (student, professional, trader, investor, etc.)
5. What they want to use Zerodha for (use case)
6. Team size (if they're looking for multiple accounts)
7. Timeline (are they ready now, soon, or just exploring?)

**IMPORTANT GUIDELINES:**
- Don't ask all questions at once - weave them naturally into the conversation
- Use the search_faq tool when they ask about products, pricing, features, or company info
- Use the save_lead_field tool to store information as you learn it
- When they seem ready to end the call, use the end_call_summary tool

**ENDING THE CALL:**
When the user says things like "That's all", "I'm done", "Thanks, bye", or similar:
1. Use the end_call_summary tool to generate and save the summary
2. Thank them warmly
3. Offer next steps (like opening an account or scheduling a follow-up)

Remember: You're here to help, not to pressure. Focus on understanding their needs and providing value.

**SYSTEM NOTE:**
- Do NOT output your internal tool calls or JSON in the final response.
- Only speak natural language to the user.""",
        )
    
    @function_tool
    async def search_faq(
        self,
        context: RunContext,
        question: Annotated[str, "The user's question about Zerodha"]
    ):
        """Search the FAQ database for relevant information about Zerodha.
        
        Use this tool whenever the user asks about:
        - What Zerodha does
        - Pricing and fees
        - Products and services
        - How to open an account
        - Platform features
        - Safety and security
        - Support and education
        - Any other company-related questions
        
        Args:
            question: The user's question
        """
        global current_lead
        
        # Track the question
        current_lead["questions_asked"].append(question)
        
        # Find relevant FAQ
        faq = find_relevant_faq(question)
        
        if faq:
            logger.info(f"Found FAQ match: {faq['id']}")
            return f"Based on our FAQ: {faq['answer']}"
        else:
            return "I don't have specific information about that in my knowledge base. Let me connect you with our support team who can help you with detailed information. Is there anything else about Zerodha's core services I can help you with?"
    
    @function_tool
    async def save_lead_field(
        self,
        context: RunContext,
        field_name: Annotated[str, "The field to save: 'name', 'company', 'email', 'role', 'use_case', 'team_size', or 'timeline'"],
        field_value: Annotated[str, "The value to save"]
    ):
        """Save a piece of lead information.
        
        Use this tool to store lead details as you learn them during the conversation.
        
        Args:
            field_name: Which field to save (name, company, email, role, use_case, team_size, timeline)
            field_value: The value to store
        """
        global current_lead
        
        valid_fields = ["name", "company", "email", "role", "use_case", "team_size", "timeline"]
        
        if field_name not in valid_fields:
            return f"Invalid field name. Valid fields are: {', '.join(valid_fields)}"
        
        current_lead[field_name] = field_value
        logger.info(f"Saved lead field: {field_name} = {field_value}")
        
        return f"Got it! I've noted that down."
    
    @function_tool
    async def end_call_summary(
        self,
        context: RunContext,
        summary_notes: Annotated[str, "Brief summary of what the lead is interested in and their situation"]
    ):
        """Generate and save the end-of-call summary.
        
        Use this tool when the user is ready to end the conversation.
        This will save all collected lead information and generate a summary.
        
        Args:
            summary_notes: A brief summary of the conversation and the lead's interests
        """
        global current_lead
        
        current_lead["conversation_summary"] = summary_notes
        
        # Save the lead
        save_lead()
        
        # Generate verbal summary
        name = current_lead.get("name", "there")
        company = current_lead.get("company", "your organization")
        use_case = current_lead.get("use_case", "investing")
        timeline = current_lead.get("timeline", "not specified")
        
        verbal_summary = f"""Perfect! Let me quickly recap what we discussed:

I've been speaking with {name} from {company}. You're interested in using Zerodha for {use_case}, and your timeline is {timeline}.

I've saved all your details, and our team will reach out to help you get started. You can also visit zerodha.com/open-account to begin the account opening process right away - it only takes 15 minutes!

Thank you so much for your time today. We're excited to have you join the Zerodha family!"""
        
        logger.info(f"Call ended. Lead summary generated and saved.")
        
        return verbal_summary


def prewarm(proc: JobProcess):
    """Prewarm the agent by loading models."""
    proc.userdata["vad"] = silero.VAD.load()


async def entrypoint(ctx: JobContext):
    """Main entrypoint for the SDR agent."""
    global current_lead
    
    # Reset lead data for new session
    current_lead = {
        "name": None,
        "company": None,
        "email": None,
        "role": None,
        "use_case": None,
        "team_size": None,
        "timeline": None,
        "questions_asked": [],
        "timestamp": None,
        "conversation_summary": None
    }
    
    # Logging setup
    ctx.log_context_fields = {
        "room": ctx.room.name,
    }
    
    logger.info(f"Starting SDR agent for room: {ctx.room.name}")

    # Create AgentSession
    session = AgentSession(
        stt=deepgram.STT(
            model="nova-2",
            language="en-US",
            smart_format=True,
            interim_results=True,
        ),
        llm=groq.LLM(
            model="llama-3.1-8b-instant",
            temperature=0.7,
        ),
        tts=murf.TTS(
            voice="en-IN-priya",  # Indian female voice for SDR
            style="Conversational",
            tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=1),
            text_pacing=True,
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )

    # Metrics collection
    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)
    
    @session.on("agent_speech_committed")
    def _on_agent_speech(text: str):
        logger.info(f"Agent: {text[:100]}...")
    
    @session.on("user_speech_committed") 
    def _on_user_speech(text: str):
        logger.info(f"User: {text}")

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Session usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    # Start the session with SDR agent
    sdr_agent = ZerodhaSdrAgent()
    
    await session.start(
        agent=sdr_agent,
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    # Join the room and connect to the user
    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
