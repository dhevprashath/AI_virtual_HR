import os
import re
from dotenv import load_dotenv
from typing import List, Dict
import google.generativeai as genai

load_dotenv()

class AIEngine:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        # Use the latest available Gemini model
        self.model = genai.GenerativeModel('models/gemini-2.5-flash')
        
        self.system_prompt = """You are a professional Human Resources interviewer conducting a structured job interview assessment.

IMPORTANT INSTRUCTIONS:
- This is a formal interview with exactly 5 questions
- Ask ONE professional interview question at a time (not casual conversation)
- Questions should assess: technical skills, problem-solving, communication, experience, and motivation
- Be understanding of the candidate's English, even if it has typos or informal language
- Focus on understanding the MEANING and INTENT of what the candidate is saying
- Maintain a professional, formal HR interview tone
- After each answer, move to the next question immediately
- Do not have casual conversation - this is an assessment interview
- Never mention you're an AI or explain your reasoning"""
    
    def generate_question(self, conversation_history: List[Dict], question_number: int) -> str:
        """Generate truly random, unique interview questions in real-time using AI"""
        try:
            import random
            import time
            
            # Extract ALL previous questions to prevent ANY repetition
            all_previous_questions = []
            all_previous_answers = []
            full_conversation = []
            
            for msg in conversation_history:
                if msg["role"] == "assistant":
                    all_previous_questions.append(msg["content"].lower().strip())
                    full_conversation.append(("HR", msg["content"]))
                elif msg["role"] == "user":
                    all_previous_answers.append(msg["content"])
                    full_conversation.append(("Candidate", msg["content"]))
            
            # Get the most recent answer
            last_answer = all_previous_answers[-1] if all_previous_answers else None
            
            if not conversation_history:
                # First question - generate completely random opening
                opening_styles = [
                    "Ask about their journey into technology/their field",
                    "Ask what excites them most about their career",
                    "Ask about their background and what brought them here",
                    "Ask what they're passionate about in their field",
                    "Ask about their learning journey",
                    "Ask what drives them professionally"
                ]
                
                style = random.choice(opening_styles)
                
                prompt = f"""{self.system_prompt}

Generate a RANDOM, UNIQUE opening interview question. 
Style: {style}

CRITICAL REQUIREMENTS:
- Make it completely random and unpredictable
- Each interview should start differently
- Be creative and engaging
- Ask ONE question only
- Make it feel like a real, live interview

Generate the opening question now:"""
                
                generation_config = {
                    "temperature": 1.0,  # Maximum randomness
                    "top_p": 0.95,
                    "top_k": 50,
                }
                
                response = self.model.generate_content(prompt, generation_config=generation_config)
                result = response.text.strip()
                
                # Extract question
                question = self._extract_question_from_response(result)
                if question:
                    return question
                return "Hello! Welcome to the interview. Please introduce yourself and tell us about your background."
            
            # For subsequent questions - generate based on context but ensure uniqueness
            # Build comprehensive context
            question_topics_covered = []
            for q in all_previous_questions:
                # Extract topic keywords from previous questions
                q_lower = q.lower()
                if any(word in q_lower for word in ['technical', 'skill', 'technology', 'programming', 'code']):
                    question_topics_covered.append('technical')
                if any(word in q_lower for word in ['project', 'work', 'experience', 'job']):
                    question_topics_covered.append('experience')
                if any(word in q_lower for word in ['problem', 'challenge', 'solve', 'difficult']):
                    question_topics_covered.append('problem-solving')
                if any(word in q_lower for word in ['team', 'collaborate', 'work with']):
                    question_topics_covered.append('teamwork')
                if any(word in q_lower for word in ['goal', 'motivation', 'career', 'future']):
                    question_topics_covered.append('goals')
                if any(word in q_lower for word in ['learn', 'study', 'improve', 'grow']):
                    question_topics_covered.append('learning')
            
            # Available topics that haven't been covered much
            all_topics = [
                'technical skills and expertise',
                'problem-solving and critical thinking',
                'project experience and achievements',
                'teamwork and collaboration',
                'leadership and communication',
                'learning and adaptability',
                'career goals and motivation',
                'handling pressure and deadlines',
                'innovation and creativity',
                'mistakes and lessons learned',
                'industry trends and knowledge',
                'work-life balance',
                'conflict resolution',
                'time management',
                'specific technologies or tools',
                'portfolio or past work',
                'challenges overcome',
                'future aspirations'
            ]
            
            # Prefer topics not heavily covered
            preferred_topics = [t for t in all_topics if not any(covered in t.lower() for covered in question_topics_covered)]
            if not preferred_topics:
                preferred_topics = all_topics
            
            selected_topic = random.choice(preferred_topics)
            
            # Build dynamic, real-time prompt
            prompt = f"""{self.system_prompt}

REAL-TIME INTERVIEW SESSION - Question {question_number} of 5

CRITICAL ANTI-REPETITION RULES:
1. DO NOT ask anything similar to previous questions
2. DO NOT repeat topics already covered
3. Generate a COMPLETELY NEW, UNIQUE question
4. Make it feel like a live, dynamic interview

ALL PREVIOUS QUESTIONS (DO NOT REPEAT THESE):
"""
            for i, q in enumerate(all_previous_questions, 1):
                prompt += f"Q{i}: {q}\n"
            
            prompt += f"""
CANDIDATE'S ANSWERS SUMMARY:
"""
            for i, ans in enumerate(all_previous_answers, 1):
                prompt += f"Answer {i}: {ans[:100]}...\n"
            
            if last_answer:
                prompt += f"""
MOST RECENT ANSWER: {last_answer[:200]}

Based on this answer, you can:
- Ask a follow-up question on a DIFFERENT aspect
- Explore a NEW topic entirely
- Dive deeper into something mentioned (but from a NEW angle)
"""
            
            prompt += f"""
TOPIC SUGGESTION: {selected_topic}
(But feel free to choose ANY other relevant topic if it's more interesting)

GENERATE A RANDOM, UNIQUE QUESTION NOW:
- Must be completely different from all previous questions
- Should feel spontaneous and real-time
- Can be about ANY job-relevant topic
- Make it engaging and thought-provoking
- ONE question only
- Be creative and unpredictable

Generate the question:"""
            
            # Use high randomness for truly unique questions
            generation_config = {
                "temperature": 1.0,  # Maximum creativity
                "top_p": 0.95,
                "top_k": 50,
            }
            
            # Generate question
            response = self.model.generate_content(prompt, generation_config=generation_config)
            result = response.text.strip()
            
            # Extract and validate question
            question = self._extract_question_from_response(result)
            
            # Anti-repetition check
            if question:
                question_lower = question.lower().strip()
                # Check similarity with previous questions
                for prev_q in all_previous_questions:
                    # Simple similarity check
                    common_words = set(question_lower.split()) & set(prev_q.split())
                    if len(common_words) > 5:  # Too similar
                        print(f"Warning: Question too similar, regenerating...")
                        # Regenerate with stronger anti-repetition
                        return self._regenerate_unique_question(conversation_history, question_number, all_previous_questions)
                
                return question
            
            # Fallback with random selection
            return self._get_random_fallback_question(question_number, all_previous_questions)
            
        except Exception as e:
            print(f"Error generating question: {e}")
            import traceback
            traceback.print_exc()
            return self._get_random_fallback_question(question_number, [])
    
    def _extract_question_from_response(self, result: str) -> str:
        """Extract clean question from AI response"""
        if not result:
            return None
        
        lines = result.split('\n')
        question = None
        
        for line in lines:
            line = line.strip()
            if (line and '?' in line and 
                not line.startswith('Question') and 
                not line.startswith('HR:') and
                not line.startswith('Q:') and
                len(line) > 10):
                question = line
                break
        
        if not question:
            result_clean = result.replace('Question:', '').replace('HR:', '').replace('Q:', '').strip()
            if '?' in result_clean:
                sentences = result_clean.split('.')
                for sentence in sentences:
                    if '?' in sentence:
                        question = sentence.strip()
                        if not question.endswith('?'):
                            question += '?'
                        break
        
        if question:
            question = question.replace('Question:', '').replace('HR:', '').replace('Q:', '').strip()
            if not question.endswith('?'):
                question += '?'
            return question
        
        return None
    
    def _regenerate_unique_question(self, conversation_history: List[Dict], question_number: int, previous_questions: List[str]) -> str:
        """Regenerate question with stronger anti-repetition"""
        import random
        
        prompt = f"""Generate a COMPLETELY DIFFERENT question. Previous questions were too similar.
Previous questions: {', '.join(previous_questions[-3:])}
Generate something TOTALLY DIFFERENT now. Be creative and unpredictable."""
        
        generation_config = {
            "temperature": 1.0,
            "top_p": 0.9,
            "top_k": 40,
        }
        
        try:
            response = self.model.generate_content(prompt, generation_config=generation_config)
            question = self._extract_question_from_response(response.text.strip())
            if question:
                return question
        except:
            pass
        
        return self._get_random_fallback_question(question_number, previous_questions)
    
    def _get_random_fallback_question(self, question_number: int, previous_questions: List[str]) -> str:
        """Get random fallback question that's different from previous"""
        import random
        
        fallback_pools = {
            1: [
                "What sparked your interest in technology and led you to pursue this career?",
                "Can you walk me through your educational background and how it relates to your career goals?",
                "What excites you most about working in this field?",
                "Tell me about your journey into technology - what got you started?",
            ],
            2: [
                "What programming languages or technologies are you most comfortable with, and why?",
                "Can you describe a technical project you worked on that you're particularly proud of?",
                "How do you approach learning a new technology or programming language?",
                "What's your experience with version control and collaborative development?",
            ],
            3: [
                "Describe a challenging problem you encountered and how you solved it.",
                "Tell me about a time when you had to work under pressure to meet a deadline.",
                "How do you handle debugging complex issues in your code?",
                "Can you share an example of how you've improved a process or system?",
            ],
            4: [
                "How do you collaborate with team members on projects?",
                "What's your approach to receiving and giving feedback?",
                "Describe a situation where you had to learn something new quickly.",
                "How do you stay motivated when working on long-term projects?",
            ],
            5: [
                "What are your career goals for the next few years?",
                "What unique skills or perspectives do you bring to a team?",
                "How do you balance learning new technologies with maintaining existing skills?",
                "What motivates you to excel in your work?",
            ]
        }
        
        pool = fallback_pools.get(question_number, fallback_pools[1])
        # Filter out questions too similar to previous
        filtered_pool = []
        for q in pool:
            q_lower = q.lower()
            is_similar = False
            for prev_q in previous_questions:
                common = set(q_lower.split()) & set(prev_q.split())
                if len(common) > 4:
                    is_similar = True
                    break
            if not is_similar:
                filtered_pool.append(q)
        
        if filtered_pool:
            return random.choice(filtered_pool)
        return random.choice(pool)
    
    def generate_response(self, conversation_history: List[Dict]) -> str:
        """Generate HR interview response based on conversation history"""
        try:
            # Safety check
            if not conversation_history:
                prompt = f"{self.system_prompt}\n\nStart the interview with a warm, welcoming greeting."
                response = self.model.generate_content(prompt)
                return response.text.strip()
            
            # Get the last user message
            last_user_msg = None
            for msg in reversed(conversation_history):
                if msg["role"] == "user":
                    last_user_msg = msg["content"]
                    break
            
            if not last_user_msg:
                return "I'm ready to continue. Please share your thoughts."
            
            # Build the full prompt with system instructions and conversation history
            # This approach is more reliable and handles all English styles
            prompt_parts = [f"""{self.system_prompt}

IMPORTANT: The candidate may use informal English, typos, or different dialects. Always understand their meaning and respond naturally. Never say you don't understand - interpret their message and respond appropriately.

Conversation so far:
"""]
            
            # Add conversation history (excluding the last user message)
            for msg in conversation_history[:-1]:
                if msg["role"] == "user":
                    prompt_parts.append(f"Candidate: {msg['content']}\n")
                elif msg["role"] == "assistant":
                    prompt_parts.append(f"HR: {msg['content']}\n")
            
            # Add the current user message
            prompt_parts.append(f"\nCandidate: {last_user_msg}\n\nHR (respond naturally and understand their meaning):")
            
            full_prompt = "".join(prompt_parts)
            
            # Generate response using simple generate_content (most reliable)
            response = self.model.generate_content(full_prompt)
            
            result = response.text.strip()
            
            # Fallback: if response seems like an error, try again with simpler prompt
            if "trouble processing" in result.lower() or "don't understand" in result.lower() or "rephrase" in result.lower():
                # Try with even simpler, more direct prompt
                simple_prompt = f"""You are an HR interviewer. The candidate just said: "{last_user_msg}"

Understand what they mean (even if there are typos or informal language) and respond naturally as an HR interviewer asking the next interview question. Be friendly and professional."""
                response = self.model.generate_content(simple_prompt)
                result = response.text.strip()
            
            return result
            
        except Exception as e:
            print(f"Error generating AI response: {e}")
            import traceback
            traceback.print_exc()
            # Return a friendly response that encourages the user
            return f"Thank you for that answer. Could you please tell me about your technical skills and experience?"
    
    def generate_score_and_feedback(self, conversation_history: List[Dict]) -> tuple:
        """Generate accurate interview score and detailed feedback based on actual responses"""
        try:
            if not conversation_history or len(conversation_history) < 2:
                return 3, "Thank you for participating in the interview. We appreciate your time."
            
            # Extract all questions and answers
            questions_asked = []
            answers_given = []
            
            for i, msg in enumerate(conversation_history):
                if msg["role"] == "assistant":
                    questions_asked.append(msg["content"])
                elif msg["role"] == "user":
                    answers_given.append(msg["content"])
            
            # Build comprehensive evaluation prompt
            prompt = f"""You are an experienced HR interviewer conducting a thorough evaluation of a candidate's interview performance.

FULL INTERVIEW TRANSCRIPT:
"""
            # Add complete conversation
            q_num = 1
            for i, msg in enumerate(conversation_history):
                if msg["role"] == "assistant":
                    prompt += f"\nHR Question {q_num}: {msg['content']}\n"
                    q_num += 1
                elif msg["role"] == "user":
                    prompt += f"Candidate Answer: {msg['content']}\n"
            
            prompt += f"""

EVALUATION CRITERIA:
Evaluate the candidate's performance across these dimensions:

1. COMMUNICATION (20%):
   - Clarity of expression
   - Professionalism in language
   - Ability to articulate thoughts
   - Understanding of questions asked

2. TECHNICAL KNOWLEDGE (25%):
   - Depth of technical skills mentioned
   - Relevance of skills to the role
   - Examples and projects discussed
   - Certifications or education mentioned

3. PROBLEM-SOLVING (20%):
   - Approach to challenges discussed
   - Analytical thinking demonstrated
   - Real-world problem-solving examples
   - Methodology and outcomes

4. EXPERIENCE & BACKGROUND (20%):
   - Relevant work experience
   - Projects and achievements
   - Learning journey and growth
   - Practical application of skills

5. MOTIVATION & FIT (15%):
   - Career goals alignment
   - Interest in the role
   - Professional motivation
   - Cultural fit indicators

SCORING GUIDELINES:
- 5/5 (Excellent): Outstanding responses, strong technical knowledge, excellent communication, clear motivation
- 4/5 (Good): Strong responses, good technical knowledge, clear communication, shows motivation
- 3/5 (Average): Adequate responses, basic technical knowledge, acceptable communication, some motivation shown
- 2/5 (Below Average): Weak responses, limited technical knowledge, unclear communication, minimal motivation
- 1/5 (Poor): Very weak responses, no technical knowledge demonstrated, poor communication, no clear motivation

IMPORTANT:
- Evaluate based on ACTUAL content of their answers, not just length
- Consider that informal English or typos don't reduce the score if the content is good
- Be fair and constructive
- Provide specific feedback based on what they actually said
- Score should reflect their actual performance, not be a default value

Now evaluate this candidate and provide:

SCORE: [number between 1-5]/5
FEEDBACK: [2-4 sentences of specific, constructive feedback based on their actual responses. Mention specific things they said well and areas for improvement. Be detailed and personalized, not generic.]

Your evaluation:"""
            
            # Use generation config for more accurate evaluation
            generation_config = {
                "temperature": 0.3,  # Lower temperature for more consistent, accurate scoring
                "top_p": 0.8,
                "top_k": 40,
            }
            
            response = self.model.generate_content(prompt, generation_config=generation_config)
            result = response.text.strip()
            
            print(f"Scoring result: {result[:200]}...")  # Debug output
            
            # Enhanced parsing
            score = None
            feedback = None
            
            # Try multiple parsing strategies
            lines = result.split('\n')
            
            # Strategy 1: Look for SCORE: pattern
            for line in lines:
                line_upper = line.upper().strip()
                if 'SCORE:' in line_upper or 'SCORE' in line_upper:
                    # Extract number
                    numbers = re.findall(r'\d+', line)
                    if numbers:
                        score = int(numbers[0])
                        score = max(1, min(5, score))  # Clamp between 1-5
                        break
            
            # Strategy 2: Look for X/5 pattern
            if score is None:
                for line in lines:
                    if '/5' in line or '/ 5' in line:
                        numbers = re.findall(r'\d+', line)
                        if numbers:
                            score = int(numbers[0])
                            score = max(1, min(5, score))
                            break
            
            # Strategy 3: Look for standalone number 1-5
            if score is None:
                for line in lines:
                    numbers = re.findall(r'\b[1-5]\b', line)
                    if numbers:
                        score = int(numbers[0])
                        break
            
            # Default score if still not found
            if score is None:
                # Analyze content to estimate score
                total_length = sum(len(msg['content']) for msg in conversation_history if msg['role'] == 'user')
                if total_length > 500:
                    score = 4
                elif total_length > 200:
                    score = 3
                else:
                    score = 2
                print(f"Warning: Could not parse score, estimated as {score} based on response length")
            
            # Extract feedback
            feedback_started = False
            feedback_lines = []
            
            # Strategy 1: Look for FEEDBACK: marker
            for i, line in enumerate(lines):
                if 'FEEDBACK:' in line.upper() or 'FEEDBACK' in line.upper():
                    feedback_started = True
                    # Get text after FEEDBACK:
                    feedback_text = line.split(':', 1)[-1].strip() if ':' in line else line.strip()
                    if feedback_text:
                        feedback_lines.append(feedback_text)
                    continue
                
                if feedback_started:
                    line_stripped = line.strip()
                    if line_stripped and not line_stripped.startswith('SCORE'):
                        feedback_lines.append(line_stripped)
                    elif not line_stripped and feedback_lines:
                        break
            
            # Strategy 2: If no FEEDBACK marker, get text after score
            if not feedback_lines:
                score_found = False
                for line in lines:
                    if score_found and line.strip():
                        if not any(x in line.upper() for x in ['SCORE', 'SCORING', 'EVALUATION']):
                            feedback_lines.append(line.strip())
                    if '/5' in line or 'SCORE' in line.upper():
                        score_found = True
            
            # Strategy 3: Use last few meaningful lines
            if not feedback_lines:
                meaningful_lines = [l.strip() for l in lines if l.strip() and len(l.strip()) > 20]
                if meaningful_lines:
                    feedback_lines = meaningful_lines[-2:]  # Last 2 meaningful lines
            
            # Clean and combine feedback
            if feedback_lines:
                feedback = ' '.join(feedback_lines).strip()
                # Remove any remaining score references
                feedback = re.sub(r'\d+/5', '', feedback)
                feedback = re.sub(r'SCORE:?\s*\d*', '', feedback, flags=re.IGNORECASE)
                feedback = feedback.strip()
            
            # Default feedback if not found
            if not feedback or len(feedback) < 20:
                # Generate generic but personalized feedback
                if score >= 4:
                    feedback = f"Excellent interview performance! You demonstrated strong knowledge and clear communication. Your responses showed good understanding of the topics discussed. Keep up the great work!"
                elif score >= 3:
                    feedback = f"Good interview performance. You provided relevant answers and showed your knowledge. Consider providing more specific examples and details in your responses to strengthen your answers further."
                else:
                    feedback = f"Thank you for participating. Your responses showed some knowledge, but consider being more detailed and specific in your answers. Practice articulating your thoughts more clearly to improve your interview performance."
                print(f"Warning: Could not parse feedback, using default based on score {score}")
            
            # Final validation
            if not feedback or len(feedback) < 10:
                feedback = "Thank you for participating in the interview. We appreciate your time and responses."
            
            print(f"Final Score: {score}/5, Feedback length: {len(feedback)}")
            
            return score, feedback
            
        except Exception as e:
            print(f"Error generating score: {e}")
            import traceback
            traceback.print_exc()
            # Return estimated score based on conversation length
            try:
                total_answers = sum(1 for msg in conversation_history if msg['role'] == 'user')
                avg_length = sum(len(msg['content']) for msg in conversation_history if msg['role'] == 'user') / max(total_answers, 1)
                
                if avg_length > 100:
                    return 4, "Good interview performance. You provided detailed answers and demonstrated your knowledge. Well done!"
                elif avg_length > 50:
                    return 3, "Thank you for participating. Your responses were adequate. Consider providing more detailed examples to strengthen your answers."
                else:
                    return 2, "Thank you for participating. Consider providing more detailed and specific answers in future interviews to better demonstrate your knowledge and skills."
            except:
                return 3, "Thank you for participating in the interview. We appreciate your time and responses."

# Global AI engine instance
ai_engine = AIEngine()

