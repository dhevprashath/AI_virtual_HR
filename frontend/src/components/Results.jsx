function Results({ score, total, feedback, onRetest, onHome }) {
  const percentage = (score / total) * 100
  const getScoreColor = () => {
    if (percentage >= 80) return 'text-green-600'
    if (percentage >= 60) return 'text-yellow-600'
    return 'text-red-600'
  }

  const getScoreBg = () => {
    if (percentage >= 80) return 'bg-green-100 border-green-300'
    if (percentage >= 60) return 'bg-yellow-100 border-yellow-300'
    return 'bg-red-100 border-red-300'
  }

  return (
    <div className={`max-w-2xl mx-auto mt-6 p-6 rounded-lg border-2 ${getScoreBg()}`}>
      <div className="text-center">
        <h2 className="text-2xl font-bold mb-4 text-gray-800">Interview Results</h2>
        
        <div className="mb-6">
          <div className={`text-6xl font-bold mb-2 ${getScoreColor()}`}>
            {score}/{total}
          </div>
          <div className={`text-2xl font-semibold ${getScoreColor()}`}>
            {percentage.toFixed(0)}%
          </div>
        </div>

        <div className="bg-white rounded-lg p-4 mb-4 border border-gray-200">
          <h3 className="font-semibold text-gray-700 mb-2">Feedback:</h3>
          <p className="text-gray-600 text-left">{feedback}</p>
        </div>

        <div className="text-sm text-gray-500 mb-6">
          Interview completed successfully
        </div>

        {/* Action Buttons */}
        <div className="flex gap-4 justify-center mt-6">
          <button
            onClick={onRetest}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-colors font-medium shadow-sm"
          >
            Re-test
          </button>
          <button
            onClick={() => {
              if (onHome) {
                onHome()
              } else {
                window.location.reload()
              }
            }}
            className="px-6 py-3 bg-gray-600 text-white rounded-lg hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 transition-colors font-medium shadow-sm"
          >
            Home
          </button>
        </div>
      </div>
    </div>
  )
}

export default Results

