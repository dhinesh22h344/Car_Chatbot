import { useEffect, useState } from 'react'
import { getTips, getWarningLights } from '../api'
import ReplyText from '../components/ReplyText'

const SEVERITY_STYLE = {
  low:    'bg-yellow-900/40 border-yellow-700 text-yellow-300',
  medium: 'bg-orange-900/40 border-orange-700 text-orange-300',
  high:   'bg-red-900/40 border-red-700 text-red-300',
}
const SEVERITY_LABEL = { low: '🟡 Monitor', medium: '🟠 Service Soon', high: '🔴 Stop Driving' }

export default function Tips() {
  const [tips, setTips] = useState([])
  const [lights, setLights] = useState([])
  const [openTip, setOpenTip] = useState(null)
  const [openLight, setOpenLight] = useState(null)
  const [tab, setTab] = useState('tips')

  useEffect(() => {
    getTips().then((r) => setTips(r.data.results || r.data)).catch(() => {})
    getWarningLights().then((r) => setLights(r.data.results || r.data)).catch(() => {})
  }, [])

  return (
    <div className="min-h-screen bg-gray-950 px-4 py-10">
      <div className="max-w-3xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-black text-white mb-2">🛠️ Maintenance & Warnings</h1>
          <p className="text-gray-400">Everything you need to keep your car healthy</p>
        </div>

        {/* Tab switcher */}
        <div className="flex bg-gray-900 border border-gray-800 rounded-xl p-1 mb-6">
          {[['tips', '🛠️ Maintenance Tips'], ['lights', '💡 Warning Lights']].map(([key, label]) => (
            <button
              key={key}
              onClick={() => setTab(key)}
              className={`flex-1 py-2 rounded-lg text-sm font-medium transition-colors ${
                tab === key ? 'bg-blue-600 text-white' : 'text-gray-400 hover:text-white'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {/* Maintenance Tips */}
        {tab === 'tips' && (
          <div className="space-y-3">
            {tips.length === 0 && (
              <div className="text-center py-12 text-gray-600">Loading tips…</div>
            )}
            {tips.map((tip) => (
              <div
                key={tip.id}
                className="bg-gray-900 border border-gray-800 hover:border-blue-700 rounded-2xl overflow-hidden transition-colors cursor-pointer"
                onClick={() => setOpenTip(openTip === tip.id ? null : tip.id)}
              >
                <div className="px-5 py-4 flex justify-between items-center">
                  <h3 className="text-white font-semibold">{tip.topic}</h3>
                  <span className="text-gray-500 text-lg">{openTip === tip.id ? '▲' : '▼'}</span>
                </div>
                {openTip === tip.id && (
                  <div className="px-5 pb-5 border-t border-gray-800">
                    <div className="mt-4 text-gray-300 text-sm">
                      <ReplyText text={tip.answer} />
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}

        {/* Warning Lights */}
        {tab === 'lights' && (
          <div className="space-y-3">
            {lights.length === 0 && (
              <div className="text-center py-12 text-gray-600">Loading warning lights…</div>
            )}
            {lights.map((light) => (
              <div
                key={light.id}
                className="bg-gray-900 border border-gray-800 hover:border-orange-700 rounded-2xl overflow-hidden transition-colors cursor-pointer"
                onClick={() => setOpenLight(openLight === light.id ? null : light.id)}
              >
                <div className="px-5 py-4 flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <h3 className="text-white font-semibold">{light.light_name}</h3>
                    <span className={`text-xs px-2 py-0.5 rounded-full border font-medium ${SEVERITY_STYLE[light.severity]}`}>
                      {SEVERITY_LABEL[light.severity]}
                    </span>
                  </div>
                  <span className="text-gray-500 text-lg">{openLight === light.id ? '▲' : '▼'}</span>
                </div>
                {openLight === light.id && (
                  <div className="px-5 pb-5 border-t border-gray-800 space-y-4">
                    <div className="mt-4">
                      <p className="text-gray-500 text-xs font-medium uppercase tracking-wide mb-1">What it means</p>
                      <p className="text-gray-300 text-sm">{light.meaning}</p>
                    </div>
                    <div>
                      <p className="text-gray-500 text-xs font-medium uppercase tracking-wide mb-1">What to do</p>
                      <p className="text-gray-300 text-sm">{light.recommended_action}</p>
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
