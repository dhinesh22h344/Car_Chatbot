import { Link } from 'react-router-dom'

const FEATURES = [
  {
    icon: '🔍',
    title: 'Car Lookup',
    desc: 'Enter any Indian car registration number to instantly see owner, insurance, PUC status, and service history.',
    to: '/lookup',
    cta: 'Lookup a car',
  },
  {
    icon: '🔧',
    title: 'Problem Diagnosis',
    desc: 'Describe your car issue in plain English. Get possible causes and step-by-step solutions instantly.',
    to: '/chat',
    cta: 'Diagnose now',
  },
  {
    icon: '💡',
    title: 'Warning Lights',
    desc: 'Ask what any dashboard warning light means and how serious it is. Know before you panic.',
    to: '/chat',
    cta: 'Ask the AI',
  },
  {
    icon: '🛠️',
    title: 'Maintenance Tips',
    desc: 'Engine oil, tyres, battery, coolant — know exactly what to check and when to service.',
    to: '/tips',
    cta: 'View tips',
  },
  {
    icon: '⛽',
    title: 'Mileage Tips',
    desc: 'Practical, proven tips to improve your fuel efficiency by up to 20%.',
    to: '/chat',
    cta: 'Get tips',
  },
  {
    icon: '📋',
    title: 'Insurance Guide',
    desc: 'Understand insurance types, PUC requirements, no-claim bonus, and renewal process.',
    to: '/chat',
    cta: 'Learn more',
  },
]

const EXAMPLE_CHATS = [
  { q: 'TN09AB1234', a: '🚗 Maruti Suzuki Swift — Rajesh Kumar. Insurance expires Aug 2025.' },
  { q: 'My car is overheating', a: '🔍 Possible causes: Low coolant, broken radiator fan, faulty thermostat...' },
  { q: 'What does check engine light mean?', a: '💡 The ECU detected a fault. If light is flashing, stop driving immediately.' },
  { q: 'How to improve mileage?', a: '⛽ Smooth driving, correct tyre pressure, timely servicing...' },
]

export default function Home() {
  return (
    <div className="min-h-screen bg-gray-950 text-white">
      {/* Hero */}
      <section className="relative py-20 px-4 text-center overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-b from-blue-950/40 to-transparent pointer-events-none" />
        <div className="relative max-w-3xl mx-auto">
          <div className="inline-flex items-center gap-2 bg-blue-900/50 border border-blue-700 text-blue-300 text-sm px-4 py-1.5 rounded-full mb-6">
            <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
            AI-powered automotive assistant
          </div>

          <h1 className="text-5xl md:text-6xl font-black mb-5 leading-tight">
            Your Smart<br />
            <span className="text-blue-400">Car Assistant</span>
          </h1>

          <p className="text-gray-400 text-lg md:text-xl mb-10 max-w-xl mx-auto">
            Car problems, warning lights, maintenance tips, vehicle lookup —
            get instant answers from an AI that knows cars inside out.
          </p>

          <div className="flex flex-col sm:flex-row gap-3 justify-center">
            <Link
              to="/chat"
              className="bg-blue-600 hover:bg-blue-500 text-white font-bold px-8 py-3.5 rounded-xl transition-colors text-lg"
            >
              Start Chatting →
            </Link>
            <Link
              to="/lookup"
              className="bg-gray-800 hover:bg-gray-700 border border-gray-700 text-white font-bold px-8 py-3.5 rounded-xl transition-colors text-lg"
            >
              🔍 Lookup Car Number
            </Link>
          </div>
        </div>
      </section>

      {/* Example chats */}
      <section className="max-w-4xl mx-auto px-4 py-12">
        <h2 className="text-xl font-bold text-center text-gray-400 mb-6">Try asking…</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
          {EXAMPLE_CHATS.map(({ q, a }) => (
            <Link
              key={q}
              to="/chat"
              className="bg-gray-900 border border-gray-800 hover:border-blue-600 rounded-xl p-4 transition-colors group"
            >
              <p className="text-blue-400 text-sm font-medium mb-1 group-hover:text-blue-300">"{q}"</p>
              <p className="text-gray-400 text-xs leading-relaxed">{a}</p>
            </Link>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="max-w-6xl mx-auto px-4 py-12">
        <h2 className="text-2xl font-bold text-center mb-10">What I can help with</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {FEATURES.map(({ icon, title, desc, to, cta }) => (
            <div
              key={title}
              className="bg-gray-900 border border-gray-800 rounded-2xl p-5 hover:border-blue-700 transition-colors"
            >
              <div className="text-3xl mb-3">{icon}</div>
              <h3 className="text-white font-bold text-lg mb-2">{title}</h3>
              <p className="text-gray-400 text-sm leading-relaxed mb-4">{desc}</p>
              <Link
                to={to}
                className="text-blue-400 hover:text-blue-300 text-sm font-medium transition-colors"
              >
                {cta} →
              </Link>
            </div>
          ))}
        </div>
      </section>

      {/* Footer note */}
      <footer className="text-center py-8 text-gray-600 text-sm border-t border-gray-900">
        Car Assistant AI — Built with Django + React + Tailwind CSS
      </footer>
    </div>
  )
}
