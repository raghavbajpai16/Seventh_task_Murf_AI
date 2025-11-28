import logging
from dotenv import load_dotenv
from livekit.agents import (
    AgentSession,
    JobContext,
    JobProcess,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    MetricsCollectedEvent
)
import livekit.plugins.silero as silero
import livekit.plugins.groq as groq
import livekit.plugins.deepgram as deepgram
import livekit.plugins.noise_cancellation as noise_cancellation
import livekit.plugins.murf as murf
from livekit.plugins.turn_detector.multilingual import MultilingualModel

try:
    from day7_grocery_agent import GroceryAgent
except ImportError as e:
    with open("import_error.log", "w") as f:
        f.write(f"Error importing GroceryAgent: {e}\n")
    raise

load_dotenv(".env.local")
logger = logging.getLogger("grocery_agent")

def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()

async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
    logger.info(f"Starting Grocery Agent for room: {ctx.room.name}")

    session = AgentSession(
        stt=deepgram.STT(
            model="nova-2", 
            language="en-US",
            smart_format=True,
            interim_results=True,
        ),
        llm=groq.LLM(
            model="llama-3.1-8b-instant", 
            temperature=0.7
        ),
        tts=murf.TTS(
            voice="en-US-natalie", 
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

    agent = GroceryAgent()
    agent.room = ctx.room
    
    await session.start(
        agent=agent,
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await ctx.connect()

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
