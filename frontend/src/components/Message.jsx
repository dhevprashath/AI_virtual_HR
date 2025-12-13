function Message({ message }) {
  const isUser = message.role === 'user'
  
  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'}`}>
      <div className={`max-w-2xl rounded-lg px-4 py-3 shadow-sm ${
        isUser 
          ? 'bg-blue-600 text-white' 
          : 'bg-white text-gray-800 border border-gray-200'
      }`}>
        <div className="text-sm font-medium mb-1">
          {isUser ? 'You' : 'HR Interviewer'}
        </div>
        <div className="text-sm whitespace-pre-wrap break-words">
          {message.content}
        </div>
      </div>
    </div>
  )
}

export default Message


