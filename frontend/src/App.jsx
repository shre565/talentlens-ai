import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import Search from './pages/Search'
import ChatSearch from './pages/ChatSearch'
import Dashboard from './pages/Dashboard'
import ResumeMatch from './pages/ResumeMatch'

function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <main className="container mx-auto px-4 py-8">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/search" element={<Search />} />
          <Route path="/chat" element={<ChatSearch />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/resume-match" element={<ResumeMatch />} />
        </Routes>
      </main>
    </div>
  )
}

export default App

