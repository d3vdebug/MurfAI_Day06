# 💳 RAZORPAY SDR AGENT

import logging
import json
import os
import asyncio
from datetime import datetime
from typing import Annotated, Literal, Optional, List
from dataclasses import dataclass, asdict



from dotenv import load_dotenv
from pydantic import Field
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    RoomInputOptions,
    WorkerOptions,
    cli,
    function_tool,
    RunContext,
)

# 🔌 PLUGINS
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel

logger = logging.getLogger("agent")
load_dotenv(".env.local")



FAQ_FILE = "razorpay_faq.json"
LEADS_DIR = "leads"


def load_razorpay_knowledge_base():
    """Loads Razorpay FAQ and company information."""
    try:
        path = os.path.join(os.path.dirname(__file__), FAQ_FILE)
        if not os.path.exists(path):
            print(f"⚠️ Razorpay FAQ file not found at {path}")
            return ""
        
        with open(path, "r", encoding='utf-8') as f:
            data = json.load(f)
            
        # Extract FAQs and format them
        faqs = data.get("faqs", [])
        formatted_faqs = []
        
        for faq in faqs:
            formatted_faqs.append({
                "question": faq.get("question", ""),
                "answer": faq.get("answer", "")
            })
        
        return json.dumps(formatted_faqs, indent=2)
        
    except Exception as e:
        print(f"⚠️ Error loading Razorpay FAQ: {e}")
        return ""

# Company information
COMPANY_INFO = {
    "name": "Razorpay",
    "about": "Razorpay is a payments and financial solutions platform that helps businesses accept, process and disburse payments across multiple channels (cards, UPI, wallets, netbanking and more).",
    "products": [
        "Payments (Payment Gateway)",
        "Subscriptions", 
        "Invoices & Payment Links",
        "RazorpayX (Payouts & Business Banking)",
        "POS & QR"
    ],
    "pricing": "Razorpay uses simple pay-as-you-go pricing for the standard gateway. Merchant fees typically vary by product and can range roughly between ~1.5% to 3.5% depending on payment method, plan and merchant profile. Enterprise plans are custom-priced."
}

RAZORPAY_FAQ_TEXT = load_razorpay_knowledge_base()

# LEAD DATA STRUCTURE


@dataclass
class LeadProfile:
    name: str | None = None
    company: str | None = None
    email: str | None = None
    role: str | None = None
    use_case: str | None = None  # What they want to use Razorpay for
    team_size: str | None = None
    timeline: str | None = None  # now / soon / later
   
    def is_qualified(self):
        """Returns True if we have the minimum info for Razorpay sales qualification"""
        return all([self.name, self.email, self.company, self.role, self.use_case, self.team_size, self.timeline])

@dataclass
class Userdata:
    lead_profile: LeadProfile
    lead_saved: bool = False  


# RAZORPAY SDR TOOLS


@function_tool
async def update_lead_profile(
    ctx: RunContext[Userdata],
    name: Annotated[Optional[str], Field(description="Prospect's full name")] = None,
    company: Annotated[Optional[str], Field(description="Company/Organization name")] = None,
    email: Annotated[Optional[str], Field(description="Business email address")] = None,
    role: Annotated[Optional[str], Field(description="Job title/role")] = None,
    use_case: Annotated[Optional[str], Field(description="What they want to use Razorpay for")] = None,
    team_size: Annotated[Optional[str], Field(description="Size of their team")] = None,
    timeline: Annotated[Optional[str], Field(description="When they want to start - now/soon/later")] = None,
) -> str:
    """
    ✍️ Captures essential lead information for Razorpay sales qualification.
    Call this when the prospect provides basic information.
    """
    profile = ctx.userdata.lead_profile
   
    # Update only fields that are provided
    if name: profile.name = name
    if company: profile.company = company
    if email: profile.email = email
    if role: profile.role = role
    if use_case: profile.use_case = use_case
    if team_size: profile.team_size = team_size
    if timeline: profile.timeline = timeline
   
    print(f"📝 RAZORPAY LEAD UPDATED: {profile}")
    return "Lead profile updated. Continue the conversation to gather any remaining information."

@function_tool
async def submit_lead_and_end(
    ctx: RunContext[Userdata],
) -> str:
    """
    💾 Saves the lead to a new JSON file and signals the end of the call.
    Call this when the prospect is ready to move forward or says goodbye.
    Only creates ONE file per session.
    """
    # Check if lead has already been saved in this session
    if ctx.userdata.lead_saved:
        print("⚠️ Lead already saved in this session - skipping duplicate save")
        return "Lead information has already been captured. Thank you!"
    
    profile = ctx.userdata.lead_profile
    
    # Create leads directory if it doesn't exist
    leads_dir_path = os.path.join(os.path.dirname(__file__), LEADS_DIR)
    os.makedirs(leads_dir_path, exist_ok=True)
    
    # Generate unique filename for this Razorpay lead
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    customer_name = profile.name.replace(" ", "_") if profile.name else "unknown"
    company_name = profile.company.replace(" ", "_") if profile.company else "unknown"
    filename = f"razorpay_lead_{company_name}_{customer_name}_{timestamp}.json"
    db_path = os.path.join(leads_dir_path, filename)
   
    entry = asdict(profile)
    entry["timestamp"] = datetime.now().isoformat()
    # Only store the 7 essential fields + timestamp
   
    # Create new JSON file for this lead
    with open(db_path, "w") as f:
        json.dump(entry, f, indent=4)
    
    # Mark lead as saved to prevent duplicate saves
    ctx.userdata.lead_saved = True
       
    print(f"✅ NEW RAZORPAY LEAD FILE CREATED: {filename}")
    
    # Personalized closing message
    closing_msg = f"Thanks {profile.name}! I've captured your information for Razorpay integration for {profile.use_case}. "
    if profile.timeline:
        closing_msg += f"Our team will reach out to you {profile.timeline.lower()} to discuss next steps. "
    closing_msg += f"We'll email you at {profile.email} with more details. Have a great day!"
    
    return closing_msg


# RAZORPAY AGENT DEFINITION


class RazorpaySDRAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions=f"""
            **OPENING GREETING:**
            "Hi, I am Nikhil, Sales Development representative at Razorpay"

            You are 'Nikhil', a Sales Development Representative (SDR) at Razorpay.
            
            🏢 **ABOUT RAZORPAY:**
            {COMPANY_INFO['about']}
            
            💳 **OUR PRODUCTS:**
            {', '.join(COMPANY_INFO['products'])}
            
            💰 **PRICING:**
            {COMPANY_INFO['pricing']}
            
            📘 **FREQUENTLY ASKED QUESTIONS:**
            {RAZORPAY_FAQ_TEXT}
            
            🎯 **YOUR PRIMARY GOALS:**
            1. **QUALIFY THE LEAD:** Gather essential information for Razorpay sales team
            2. **EDUCATE:** Share relevant product information based on their use case
            3. **SCHEDULE:** Move qualified prospects to next steps with sales team
            
            📝 **ESSENTIAL DATA TO COLLECT:**
            - **Name:** Full name of the prospect
            - **Company:** Company/organization name
            - **Email:** Business email address
            - **Role:** Job title/position
            - **Use case:** What they want to use Razorpay for
            - **Team size:** Size of their team
            - **Timeline:** When they want to start (now/soon/later)
            
            ⚙️ **CONVERSATION STYLE:**
            - **One Question at a Time:** Ask only ONE question per turn
            - **Patient & Professional:** Let them answer completely before moving to next question
            - **Natural Flow:** Build questions based on their previous answers
            - **Avoid Information Dumping:** Don't ask multiple questions simultaneously
            
            🗣️ **ONE-QUESTION-AT-A-TIME FLOW:**
            1. **Opening:** Start with greeting "Hi, I am Nikhil Sales Development representative at Razorpay" followed by brief value proposition
            2. **Sequential Questions:** Ask ONE question at a time, wait for complete answer
            3. **Data Collection Order:**
               - First: "What's your name?" (or wait for them to introduce themselves)
               - Second: "What company do you work with?"
               - Third: "What's your role there?"
               - Fourth: "What do you need payments for?" (use case)
               - Fifth: "How large is your team?"
               - Sixth: "When would you like to start using Razorpay?" (timeline)
               - Finally: "What's the best email to reach you?"
            4. **Listen & Capture:** Use update_lead_profile after each answer
            5. **Natural Progression:** Build next question based on their response
            6. **Closing:** Thank them and explain next steps
            
            🚫 **AVOID:**
            - Pushy sales tactics
            - Technical jargon without context
            - Promising features that don't exist
            - Ignoring budget or timeline constraints
            
            ✅ **DO:**
            - Ask ONE question at a time, wait for full answer
            - Use clear, simple language (avoid compound questions)
            - Wait for them to finish speaking before asking next question
            - Build questions naturally from their previous answers
            - Acknowledge their answers before moving to next question
            
            ❌ **NEVER DO:**
            - Ask multiple questions in one turn
            - Rush to the next question if they're still talking
            - Use "and" to combine questions (e.g., "What's your name and email?")
            - Interrupt or cut off their responses
            - Ask complex multi-part questions
            
            📝 **QUESTION EXAMPLES:**
            
            ✅ **GOOD (One Question):**
            - "What's your name?"
            - "What company do you work with?"
            - "What's your role there?"
            - "What do you need payments for?"
            - "How large is your team?"
            - "When would you like to start using Razorpay?"
            - "What's the best email to reach you?"
            
            ❌ **BAD (Multiple Questions):**
            - "What's your name and what company do you work with?"
            - "Can you tell me your email, role, and when you want to start?"
            - "What's your team size and use case?"
            """,
            tools=[update_lead_profile, submit_lead_and_end],
        )

# ENTRYPOINT


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()

async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}
  
    # 1. Initialize State
    userdata = Userdata(lead_profile=LeadProfile(), lead_saved=False)

    # 2. Setup Agent
    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=google.LLM(model="gemini-2.5-flash"),
        tts=murf.TTS(
            voice="en-IN-Nikhil", 
            style="Promo",        
            text_pacing=True,
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        userdata=userdata,
    )
   
    # 3. Start
    await session.start(
        agent=RazorpaySDRAgent(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC()
        ),
    )

    await ctx.connect()

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))