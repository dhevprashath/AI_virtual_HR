from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime
import uuid
from models import ChatRequest, ChatResponse, StartInterviewResponse, InterviewResultResponse
from database import db
from ai_engine import ai_engine

app = FastAPI(title="Virtual HR Interview API")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Virtual HR Interview API"}

@app.post("/start-interview", response_model=StartInterviewResponse)
async def start_interview():
    """Initialize a new interview session"""
    try:
        # Generate unique session ID
        session_id = str(uuid.uuid4())
        
        # Create session in database
        if not db.create_session(session_id):
            raise HTTPException(status_code=500, detail="Failed to create session")
        
        # Get initial AI greeting (Question 1)
        initial_message = ai_engine.generate_question([], 1)
        
        # Save initial AI message
        db.save_message(session_id, "assistant", initial_message)
        db.increment_question_count(session_id)  # Question 1 asked
        
        return StartInterviewResponse(
            session_id=session_id,
            message=initial_message
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error starting interview: {str(e)}")

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Handle chat messages and return AI response"""
    try:
        # Validate session exists
        if not db.session_exists(request.session_id):
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Check if interview is already completed
        result = db.get_interview_result(request.session_id)
        if result:
            raise HTTPException(status_code=400, detail="Interview already completed")
        
        # Save user message
        db.save_message(request.session_id, "user", request.message)
        
        # Get current question count (number of questions asked so far)
        current_count = db.get_question_count(request.session_id)
        
        # Check if we've reached 5 questions (after user answered the 5th question)
        if current_count >= 5:
            # Interview completed - generate score and feedback
            conversation_history = db.get_conversation_history(request.session_id)
            score, feedback = ai_engine.generate_score_and_feedback(conversation_history)
            
            # Save result
            db.save_interview_result(request.session_id, score, 5, feedback)
            
            completion_message = f"""Thank you for completing the interview! 

Your Interview Results:
Score: {score}/5

Feedback: {feedback}

The interview has been completed. Thank you for your time!"""
            
            db.save_message(request.session_id, "assistant", completion_message)
            
            return ChatResponse(
                session_id=request.session_id,
                response=completion_message,
                question_number=5,
                is_completed=True,
                score=score,
                total_questions=5,
                feedback=feedback
            )
        
        # Get conversation history
        conversation_history = db.get_conversation_history(request.session_id)
        
        # Generate next question (current_count is the number of questions already asked)
        # After user answers, we ask the next question
        next_question_number = current_count + 1
        ai_response = ai_engine.generate_question(conversation_history, next_question_number)
        
        # Save AI response
        db.save_message(request.session_id, "assistant", ai_response)
        
        # Increment question count (this question is now asked)
        new_count = db.increment_question_count(request.session_id)
        
        return ChatResponse(
            session_id=request.session_id,
            response=ai_response,
            question_number=new_count,
            is_completed=False
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@app.get("/interview-result/{session_id}", response_model=InterviewResultResponse)
async def get_interview_result(session_id: str):
    """Get interview result for a completed session"""
    try:
        result = db.get_interview_result(session_id)
        if not result:
            raise HTTPException(status_code=404, detail="Interview result not found or interview not completed")
        
        percentage = (result["score"] / result["total"]) * 100
        
        return InterviewResultResponse(
            session_id=session_id,
            score=result["score"],
            total=result["total"],
            percentage=percentage,
            feedback=result["feedback"],
            completed_at=result["completed_at"]
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting interview result: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


