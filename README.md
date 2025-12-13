# Virtual HR Interview AI

An AI-powered virtual HR interviewer application where AI acts as a professional HR interviewer, asking adaptive interview questions based on user responses.

## 🎯 Features

- AI-powered HR interviewer with context-aware conversations
- Adaptive questioning based on candidate responses
- Real-time chat interface
- MongoDB integration for session and message storage
- Professional interview flow for both freshers and experienced candidates

## 🧩 Tech Stack

### Frontend
- React.js (Vite)
- Tailwind CSS
- Axios

### Backend
- Python FastAPI
- Google Gemini AI
- MongoDB

## 📁 Project Structure

```
AI_virtual_HR/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatBox.jsx
│   │   │   ├── Message.jsx
│   │   │   └── InputBox.jsx
│   │   ├── pages/
│   │   │   └── Interview.jsx
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
├── backend/
│   ├── main.py
│   ├── ai_engine.py
│   ├── database.py
│   ├── models.py
│   └── requirements.txt
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- MongoDB (local or cloud instance)
- Google Gemini API Key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - Windows:
   ```bash
   venv\Scripts\activate
   ```
   - Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the `backend` directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
MONGODB_URI=mongodb://localhost:27017/
MONGODB_DB_NAME=virtual_hr
```

6. Make sure MongoDB is running on your system.

7. Start the backend server:
```bash
python main.py
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env` file in the `frontend` directory (optional, defaults to localhost:8000):
```env
VITE_API_BASE_URL=http://localhost:8000
```

4. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:5173`

## 🔐 Getting API Keys

### Google Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key and add it to your `.env` file

### MongoDB Setup

#### Local MongoDB
1. Download and install MongoDB from [mongodb.com](https://www.mongodb.com/try/download/community)
2. Start MongoDB service
3. Use the default connection string: `mongodb://localhost:27017/`

#### MongoDB Atlas (Cloud)
1. Create a free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a new cluster
3. Get your connection string and update `MONGODB_URI` in `.env`

## 📡 API Endpoints

### POST `/start-interview`
Initialize a new interview session.

**Response:**
```json
{
  "session_id": "uuid-string",
  "message": "Hello! Welcome to the interview..."
}
```

### POST `/chat`
Send a message and get AI response.

**Request:**
```json
{
  "session_id": "uuid-string",
  "message": "User's answer"
}
```

**Response:**
```json
{
  "session_id": "uuid-string",
  "response": "AI HR response"
}
```

## 🗄️ Database Schema

### InterviewSession Collection
- `session_id` (string): Unique session identifier
- `created_at` (datetime): Session creation timestamp

### Messages Collection
- `session_id` (string): Associated session ID
- `role` (string): "user" or "assistant"
- `content` (string): Message content
- `timestamp` (datetime): Message timestamp

## 🎨 Features

- **Adaptive Interviewing**: AI asks follow-up questions based on your answers
- **Context Awareness**: AI remembers the entire conversation
- **Professional Tone**: AI behaves like a real HR interviewer
- **Real-time Chat**: Smooth chat interface with loading indicators
- **Session Management**: All conversations are saved in MongoDB

## 🛠️ Development

### Backend Development
```bash
cd backend
python main.py
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Building for Production

Frontend:
```bash
cd frontend
npm run build
```

Backend:
The backend is ready for production. Use a production ASGI server like:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📝 Notes

- The AI uses a system prompt to maintain HR interviewer persona
- All messages are stored in MongoDB for future reference
- The interview starts automatically when the page loads
- Input is disabled while AI is processing

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is open source and available under the MIT License.


