from pymongo import MongoClient
from datetime import datetime
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
        db_name = os.getenv("MONGODB_DB_NAME", "virtual_hr")
        self.client = MongoClient(mongodb_uri)
        self.db = self.client[db_name]
        self.sessions = self.db["interview_sessions"]
        self.messages = self.db["messages"]
    
    def create_session(self, session_id: str) -> bool:
        """Create a new interview session"""
        try:
            session_data = {
                "session_id": session_id,
                "created_at": datetime.utcnow(),
                "question_count": 0,
                "status": "in_progress",
                "score": None,
                "total_questions": 5
            }
            self.sessions.insert_one(session_data)
            return True
        except Exception as e:
            print(f"Error creating session: {e}")
            return False
    
    def increment_question_count(self, session_id: str) -> int:
        """Increment question count and return new count"""
        try:
            result = self.sessions.find_one_and_update(
                {"session_id": session_id},
                {"$inc": {"question_count": 1}},
                return_document=True
            )
            return result.get("question_count", 0) if result else 0
        except Exception as e:
            print(f"Error incrementing question count: {e}")
            return 0
    
    def get_question_count(self, session_id: str) -> int:
        """Get current question count"""
        try:
            session = self.sessions.find_one({"session_id": session_id})
            return session.get("question_count", 0) if session else 0
        except Exception as e:
            print(f"Error getting question count: {e}")
            return 0
    
    def save_interview_result(self, session_id: str, score: int, total: int, feedback: str) -> bool:
        """Save interview result"""
        try:
            self.sessions.update_one(
                {"session_id": session_id},
                {
                    "$set": {
                        "status": "completed",
                        "score": score,
                        "total_questions": total,
                        "feedback": feedback,
                        "completed_at": datetime.utcnow()
                    }
                }
            )
            return True
        except Exception as e:
            print(f"Error saving interview result: {e}")
            return False
    
    def get_interview_result(self, session_id: str) -> Optional[Dict]:
        """Get interview result"""
        try:
            session = self.sessions.find_one({"session_id": session_id})
            if session and session.get("status") == "completed":
                return {
                    "score": session.get("score", 0),
                    "total": session.get("total_questions", 5),
                    "feedback": session.get("feedback", ""),
                    "completed_at": session.get("completed_at")
                }
            return None
        except Exception as e:
            print(f"Error getting interview result: {e}")
            return None
    
    def session_exists(self, session_id: str) -> bool:
        """Check if session exists"""
        return self.sessions.find_one({"session_id": session_id}) is not None
    
    def save_message(self, session_id: str, role: str, content: str) -> bool:
        """Save a message to the database"""
        try:
            message_data = {
                "session_id": session_id,
                "role": role,
                "content": content,
                "timestamp": datetime.utcnow()
            }
            self.messages.insert_one(message_data)
            return True
        except Exception as e:
            print(f"Error saving message: {e}")
            return False
    
    def get_conversation_history(self, session_id: str) -> List[Dict]:
        """Get all messages for a session"""
        try:
            messages = self.messages.find(
                {"session_id": session_id}
            ).sort("timestamp", 1)
            
            history = []
            for msg in messages:
                history.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
            return history
        except Exception as e:
            print(f"Error getting conversation history: {e}")
            return []

# Global database instance
db = Database()


