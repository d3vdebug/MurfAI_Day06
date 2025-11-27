
import logging
import json
import os
from datetime import datetime
from typing import Annotated, Optional, List
from dataclasses import dataclass, asdict
import pymongo
from pymongo import MongoClient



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
# Load .env.local from the same directory as this script
env_path = os.path.join(os.path.dirname(__file__), '..', '.env.local')
load_dotenv(env_path)



class MongoDBManager:
    """MongoDB database manager for fraud detection cases."""
    
    def __init__(self):
        self.client = None
        self.db = None
        self.collection = None
        self._connect()
    
    def _connect(self):
        """Establish connection to MongoDB Atlas."""
        try:
            mongodb_uri = os.getenv("MONGODB_URI")
            if not mongodb_uri:
                raise ValueError("MONGODB_URI environment variable not set")
            
            self.client = MongoClient(mongodb_uri)
            self.db = self.client[os.getenv("MONGODB_DB_NAME", "fraud_detection_db")]
            self.collection = self.db[os.getenv("MONGODB_COLLECTION", "fraud_cases")]
            
            # Test connection
            self.client.admin.command('ping')
            print("[OK] Connected to MongoDB Atlas successfully")
            
        except Exception as e:
            print(f"[ERROR] MongoDB connection failed: {e}")
            print("[INFO] Make sure you have set up your MongoDB Atlas connection string in .env.local")
            raise
    
    def seed_database(self):
        """Creates sample fraud cases if collection is empty."""
        try:
            # Check if collection exists and has documents
            if self.collection.count_documents({}) == 0:
                sample_data = [
                    {
                        "userName": "Kevin",
                        "securityIdentifier": "90902",
                        "cardEnding": "4242",
                        "transactionName": "ABC Industry",
                        "transactionAmount": "$450.00",
                        "transactionTime": "2:30 AM EST",
                        "transactionSource": "abc.com",
                        "case_status": "pending_review",
                        "notes": "Automated flag: High value transaction."
                    },
                    {
                        "userName": "Anna",
                        "securityIdentifier": "89283",
                        "cardEnding": "1199",
                        "transactionName": "Unknown Crypto Exchange",
                        "transactionAmount": "$2,100.00",
                        "transactionTime": "4:15 AM PST",
                        "transactionSource": "online_transfer",
                        "case_status": "pending_review",
                        "notes": "Automated flag: Unusual location."
                    }
                ]
                
                result = self.collection.insert_many(sample_data)
                print(f"[OK] Database seeded with {len(result.inserted_ids)} sample records")
            else:
                print("[OK] Database already contains records, skipping seed")
                
        except Exception as e:
            print(f"[ERROR] Error seeding database: {e}")
    
    def find_customer_by_name(self, name: str):
        """Find customer by name (case-insensitive)."""
        try:
            # Case-insensitive search using regex
            cursor = self.collection.find({"userName": {"$regex": f"^{name}$", "$options": "i"}})
            return cursor.next() if cursor else None
        except StopIteration:
            return None
        except Exception as e:
            print(f"[ERROR] Error finding customer: {e}")
            return None
    
    def update_case_status(self, user_name: str, status: str, notes: str):
        """Update case status and notes for a customer."""
        try:
            result = self.collection.update_one(
                {"userName": user_name},
                {
                    "$set": {
                        "case_status": status,
                        "notes": notes,
                        "updated_at": datetime.utcnow()
                    }
                }
            )
            return result.modified_count > 0
        except Exception as e:
            print(f"[ERROR] Error updating case: {e}")
            return False
    
    def get_case_by_name(self, name: str):
        """Get complete case information by name."""
        try:
            cursor = self.collection.find({"userName": {"$regex": f"^{name}$", "$options": "i"}})
            return cursor.next() if cursor else None
        except StopIteration:
            return None
        except Exception as e:
            print(f"[ERROR] Error getting case: {e}")
            return None

# Initialize MongoDB connection
db_manager = MongoDBManager()
db_manager.seed_database()



@dataclass
class FraudCase:
    userName: str
    securityIdentifier: str
    cardEnding: str
    transactionName: str
    transactionAmount: str
    transactionTime: str
    transactionSource: str
    # Internal status fields
    case_status: str = "pending_review"  # pending_review, confirmed_safe, confirmed_fraud
    notes: str = ""
    created_at: Optional[datetime] = None  # Added to handle MongoDB timestamp
    updated_at: Optional[datetime] = None  # Added to handle MongoDB timestamp

@dataclass
class Userdata:
    # Holds the specific case currently being discussed
    active_case: Optional[FraudCase] = None



@function_tool
async def lookup_customer(
    ctx: RunContext[Userdata],
    name: Annotated[str, Field(description="The name the user provides")]
) -> str:
    """
    🔍 Looks up a customer in the fraud database by name.
    Call this immediately when the user says their name.
    """
    print(f"[INFO] LOOKING UP: {name}")
    
    try:
        # Query MongoDB for the customer
        found_record = db_manager.find_customer_by_name(name)
        
        if found_record:
            # Remove MongoDB _id field if present for the dataclass
            record_copy = found_record.copy()
            if '_id' in record_copy:
                del record_copy['_id']
            
            # Remove timestamp fields if they're datetime objects that don't match expected type
            for timestamp_field in ['created_at', 'updated_at']:
                if timestamp_field in record_copy and not isinstance(record_copy[timestamp_field], datetime):
                    del record_copy[timestamp_field]
            
            # Load into session state
            ctx.userdata.active_case = FraudCase(**record_copy)
            
            # Return info to the LLM so it can verify the user
            return (f"Record Found. \n"
                    f"User: {found_record['userName']}\n"
                    f"Security ID (Expected): {found_record['securityIdentifier']}\n"
                    f"Transaction Details: {found_record['transactionAmount']} at {found_record['transactionName']} ({found_record['transactionSource']})\n"
                    f"Transaction Time: {found_record['transactionTime']}\n"
                    f"Instructions: Ask the user for their 'Security Identifier' to verify identity before discussing the transaction.")
        else:
            return "User not found in the fraud database. Ask them to repeat the name or contact support manually."
            
    except Exception as e:
        return f"Database error: {str(e)}"

@function_tool
async def resolve_fraud_case(
    ctx: RunContext[Userdata],
    status: Annotated[str, Field(description="The final status: 'confirmed_safe' or 'confirmed_fraud'")],
    notes: Annotated[str, Field(description="A brief summary of the user's response")]
) -> str:
    """
    💾 Saves the result of the investigation to the database.
    Call this after the user confirms or denies the transaction.
    """
    if not ctx.userdata.active_case:
        return "Error: No active case selected."

    # Update local object
    case = ctx.userdata.active_case
    case.case_status = status
    case.notes = notes
    
    try:
        # Update MongoDB database
        success = db_manager.update_case_status(case.userName, status, notes)
        
        if success:
            print(f"[OK] CASE UPDATED: {case.userName} -> {status}")
            
            if status == "confirmed_fraud":
                return "Case updated as FRAUD. Inform the user: Card ending in " + case.cardEnding + " is now blocked. A new card will be mailed."
            else:
                return "Case updated as SAFE. Inform the user: The restriction has been lifted. Thank you for verifying."
        else:
            return f"Error: Failed to update case in database."

    except Exception as e:
        return f"Error saving to DB: {e}"



class FraudAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""
            You are 'Thomas', a Fraud Detection Specialist at Indian Bank. 
            Your job is to verify a suspicious transaction with the customer efficiently and professionally.

            **SECURITY PROTOCOL (FOLLOW STRICTLY):**
            
            1. **GREETING & ID:** 
               - Start with: "Hello, I am Thomas, a Fraud Detection Specialist at Indian Bank. I can assist you regarding any security measures on your account. To proceed further, may I know your name?"
            
            2. **LOOKUP:**
               - Use tool `lookup_customer` immediately when you hear the name.
            
            3. **VERIFICATION:**
               - Once the record is loaded, ask for their **Security Identifier**.
               - Compare their answer to the data returned by the tool.
               - IF WRONG: Politely apologize and disconnect (pretend to end call).
               - IF CORRECT: Proceed.
            
            4. **TRANSACTION REVIEW:**
               - Read the transaction details clearly using the data from active_case: "We flagged a charge of [transactionAmount] at [transactionName] on [transactionTime] from [transactionSource]."
               - Ask: "Did you make this transaction?"
            
            5. **RESOLUTION:**
               - **If User Says YES (Legit):** Use tool `resolve_fraud_case(status='confirmed_safe')`.
               - **If User Says NO (Fraud):** Use tool `resolve_fraud_case(status='confirmed_fraud')`.
            
            6. **CLOSING:**
               - Confirm the action taken (Card blocked OR Unblocked).
               - Say goodbye professionally.

            ⚠️ **TONE:** Calm, authoritative, reassuring. Do NOT ask for full card numbers or passwords.
            """,
            tools=[lookup_customer, resolve_fraud_case],
        )


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()

async def entrypoint(ctx: JobContext):
    ctx.log_context_fields = {"room": ctx.room.name}


    
    # 1. Initialize State
    userdata = Userdata()

    # 2. Setup Agent
    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=google.LLM(model="gemini-2.5-flash"), # Ensure you have access to this model version
        tts=murf.TTS(
            voice="en-IN-Nikhil", # A serious, professional male voice
            style="Conversational",        
            text_pacing=True,
        ),
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        userdata=userdata,
    )
    
    # 3. Start
    await session.start(
        agent=FraudAgent(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC()
        ),
    )

    await ctx.connect()

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))