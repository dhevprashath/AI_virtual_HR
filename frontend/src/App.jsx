import { useState } from 'react'
import Home from './pages/Home'
import Interview from './pages/Interview'

function App() {
  const [currentPage, setCurrentPage] = useState('home')

  const handleGetStarted = () => {
    setCurrentPage('interview')
  }

  const handleGoHome = () => {
    setCurrentPage('home')
  }

  return (
    <div className="min-h-screen">
      {currentPage === 'home' ? (
        <Home onGetStarted={handleGetStarted} />
      ) : (
        <Interview onGoHome={handleGoHome} />
      )}
    </div>
  )
}

export default App


