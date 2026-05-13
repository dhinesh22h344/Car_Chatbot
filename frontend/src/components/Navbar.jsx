import { Link, useLocation } from 'react-router-dom'
import logo from '../assets/logo.png'

const LINKS = [
  { to: '/', label: 'Home' },
  { to: '/chat', label: 'AI Chat' },
  { to: '/lookup', label: 'Car Lookup' },
  { to: '/tips', label: 'Maintenance' },
]

export default function Navbar() {
  const { pathname } = useLocation()

  return (
    <nav className="bg-gray-900 border-b border-gray-800 sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 h-14 flex items-center justify-between">
        {/* Logo */}
        <Link to="/" className="flex items-center gap-2">
          <img src={logo} alt="CarAssist logo" className="h-8 w-8 object-contain" />
          <span className="text-white font-bold text-lg">Car Assistant</span>
          <span className="text-xs bg-blue-600 text-white px-2 py-0.5 rounded-full font-medium">AI</span>
        </Link>

        {/* Links */}
        <div className="flex items-center gap-1">
          {LINKS.map(({ to, label }) => (
            <Link
              key={to}
              to={to}
              className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
                pathname === to
                  ? 'bg-blue-600 text-white'
                  : 'text-gray-400 hover:text-white hover:bg-gray-800'
              }`}
            >
              {label}
            </Link>
          ))}
        </div>
      </div>
    </nav>
  )
}
