import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import Chat from './pages/Chat'
import Lookup from './pages/Lookup'
import Tips from './pages/Tips'

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-950 flex flex-col">
        <Navbar />
        <main className="flex-1">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/chat" element={<Chat />} />
            <Route path="/lookup" element={<Lookup />} />
            <Route path="/tips" element={<Tips />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
