# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

### Step 2: Configure Backend

Create `backend/.env` file:
```env
GEMINI_API_KEY=your_api_key_here
MONGODB_URI=mongodb://localhost:27017/
MONGODB_DB_NAME=virtual_hr
```

### Step 3: Start MongoDB

Make sure MongoDB is running on your system.

### Step 4: Start Backend

```bash
cd backend
python main.py
```

Backend runs on: `http://localhost:8000`

### Step 5: Frontend Setup

Open a new terminal:
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on: `http://localhost:5173`

### Step 6: Open Browser

Navigate to: `http://localhost:5173`

The interview will start automatically!

## 📝 Notes

- Get Gemini API key from: https://makersuite.google.com/app/apikey
- MongoDB must be running before starting the backend
- Both servers must be running simultaneously

