import Message from './Message'

function ChatBox({ messages, isLoading, chatEndRef, questionNumber }) {
  return (
    <div className="h-full overflow-y-auto px-4 py-4 space-y-4">
      {messages.map((message, index) => (
        <Message 
          key={index} 
          message={message}
        />
      ))}
      
      {isLoading && (
        <div className="flex justify-start">
          <div className="bg-white rounded-lg shadow-sm border border-gray-200 px-4 py-3 max-w-2xl">
            <div className="flex items-center space-x-2 text-gray-500">
              <div className="flex space-x-1">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
              </div>
              <span className="text-sm">HR is typing...</span>
            </div>
          </div>
        </div>
      )}
      
      <div ref={chatEndRef} />
    </div>
  )
}

export default ChatBox


