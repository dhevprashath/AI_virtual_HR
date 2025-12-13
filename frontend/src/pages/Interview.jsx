import { useState, useEffect, useRef } from 'react'
import ChatBox from '../components/ChatBox'
import InputBox from '../components/InputBox'
import Results from '../components/Results'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

function Interview({ onGoHome = null }) {
  const [messages, setMessages] = useState([])
  const [sessionId, setSessionId] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [isInitializing, setIsInitializing] = useState(true)
  const [questionNumber, setQuestionNumber] = useState(0)
  const [isCompleted, setIsCompleted] = useState(false)
  const [results, setResults] = useState(null)
  const chatEndRef = useRef(null)

  useEffect(() => {
    startInterview()
  }, [])

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  const startInterview = async (resetState = true) => {
    try {
      if (resetState) {
        setIsInitializing(true)
        setIsCompleted(false)
        setResults(null)
        setQuestionNumber(0)
        setMessages([])
        setIsLoading(false)
      }
      
      const response = await axios.post(`${API_BASE_URL}/start-interview`)
      setSessionId(response.data.session_id)
      setMessages([{
        role: 'assistant',
        content: response.data.message
      }])
      
      if (resetState) {
        setIsInitializing(false)
      }
    } catch (error) {
      console.error('Error starting interview:', error)
      setMessages([{
        role: 'assistant',
        content: 'Sorry, there was an error starting the interview. Please try again.'
      }])
      setIsInitializing(false)
    }
  }

  const handleRetest = () => {
    // Reset everything and start a new interview
    startInterview(true)
  }

  const handleHome = () => {
    // Navigate back to home page
    if (onGoHome) {
      onGoHome()
    } else {
      window.location.reload()
    }
  }

  const handleSendMessage = async (message) => {
    if (!message.trim() || !sessionId || isLoading) return

    const userMessage = {
      role: 'user',
      content: message
    }

    setMessages(prev => [...prev, userMessage])
    setIsLoading(true)

    try {
      const response = await axios.post(`${API_BASE_URL}/chat`, {
        session_id: sessionId,
        message: message
      })

      const aiMessage = {
        role: 'assistant',
        content: response.data.response
      }

      setMessages(prev => [...prev, aiMessage])
      
      // Update question number
      if (response.data.question_number) {
        setQuestionNumber(response.data.question_number)
      }
      
      // Check if interview is completed
      if (response.data.is_completed) {
        setIsCompleted(true)
        setResults({
          score: response.data.score,
          total: response.data.total_questions,
          feedback: response.data.feedback
        })
      }
    } catch (error) {
      console.error('Error sending message:', error)
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: 'Sorry, there was an error processing your message. Please try again.'
      }])
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="flex flex-col h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200 px-6 py-4">
        <div className="max-w-4xl mx-auto">
          <div className="flex justify-between items-center">
            <div>
              <h1 className="text-2xl font-bold text-gray-800">Virtual HR Interview</h1>
              <p className="text-sm text-gray-600 mt-1">AI-Powered Interview Assistant</p>
            </div>
            {!isCompleted && questionNumber > 0 && (
              <div className="text-right">
                <div className="text-sm text-gray-500">Question</div>
                <div className="text-2xl font-bold text-blue-600">{questionNumber}/5</div>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Chat Area */}
      <div className="flex-1 overflow-hidden">
        <div className="h-full max-w-4xl mx-auto px-4 py-6">
          {isInitializing ? (
            <div className="flex items-center justify-center h-full">
              <div className="text-center">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
                <p className="mt-4 text-gray-600">Starting interview...</p>
              </div>
            </div>
          ) : (
            <>
              <ChatBox 
                messages={messages} 
                isLoading={isLoading}
                chatEndRef={chatEndRef}
                questionNumber={questionNumber}
              />
              {isCompleted && results && (
                <Results 
                  score={results.score}
                  total={results.total}
                  feedback={results.feedback}
                  onRetest={handleRetest}
                  onHome={handleHome}
                />
              )}
            </>
          )}
        </div>
      </div>

      {/* Input Area */}
      {!isInitializing && !isCompleted && (
        <div className="bg-white border-t border-gray-200 px-4 py-4">
          <div className="max-w-4xl mx-auto">
            <InputBox 
              onSendMessage={handleSendMessage}
              disabled={isLoading || isCompleted}
            />
          </div>
        </div>
      )}
    </div>
  )
}

export default Interview


