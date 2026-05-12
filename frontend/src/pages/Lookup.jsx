import { useState } from 'react'
import { sendMessage } from '../api'
import ReplyText from '../components/ReplyText'

const SAMPLE_NUMBERS = ['TN09AB1234', 'MH02CG5678', 'KA03MN9012', 'DL04CF3344']

export default function Lookup() {
  const [query, setQuery] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const lookup = async (number) => {
    const num = (number || query).trim().toUpperCase()
    if (!num) return
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const { data } = await sendMessage(num)
      setResult(data)
    } catch {
      setError('Failed to reach server. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const carData = result?.data
  const isExpired = (dateStr) => dateStr && new Date(dateStr) < new Date()

  return (
    <div className="min-h-screen bg-gray-950 px-4 py-10">
      <div className="max-w-2xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-black text-white mb-2">🔍 Vehicle Lookup</h1>
          <p className="text-gray-400">Enter an Indian car registration number to get details</p>
        </div>

        {/* Search box */}
        <div className="bg-gray-900 border border-gray-800 rounded-2xl p-6 mb-6">
          <div className="flex gap-3">
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value.toUpperCase())}
              onKeyDown={(e) => e.key === 'Enter' && lookup()}
              placeholder="e.g. TN09AB1234"
              className="flex-1 bg-gray-800 border border-gray-700 rounded-xl px-4 py-3 text-white text-lg font-mono tracking-widest placeholder-gray-600 focus:outline-none focus:border-blue-500 transition-colors uppercase"
            />
            <button
              onClick={() => lookup()}
              disabled={loading || !query.trim()}
              className="bg-blue-600 hover:bg-blue-500 disabled:opacity-40 text-white font-bold px-6 py-3 rounded-xl transition-colors"
            >
              {loading ? '…' : 'Search'}
            </button>
          </div>

          {/* Sample numbers */}
          <div className="mt-4">
            <p className="text-gray-600 text-xs mb-2">Try these sample numbers:</p>
            <div className="flex flex-wrap gap-2">
              {SAMPLE_NUMBERS.map((n) => (
                <button
                  key={n}
                  onClick={() => { setQuery(n); lookup(n) }}
                  className="text-xs bg-gray-800 border border-gray-700 hover:border-blue-500 text-gray-400 hover:text-white px-3 py-1.5 rounded-lg font-mono transition-colors"
                >
                  {n}
                </button>
              ))}
            </div>
          </div>
        </div>

        {error && (
          <div className="bg-red-900/30 border border-red-700 text-red-300 rounded-xl p-4 mb-4 text-sm">
            {error}
          </div>
        )}

        {/* Result — structured card */}
        {result && carData && (
          <div className="bg-gray-900 border border-blue-800 rounded-2xl p-6 space-y-4">
            <div className="flex items-center gap-3 pb-3 border-b border-gray-800">
              <span className="text-3xl">🚗</span>
              <div>
                <h2 className="text-white font-black text-xl">{carData.brand} {carData.model_name}</h2>
                <p className="text-blue-400 font-mono text-sm">{carData.car_number}</p>
              </div>
              <span className="ml-auto bg-green-900/50 border border-green-700 text-green-300 text-xs px-3 py-1 rounded-full">
                Found
              </span>
            </div>

            <div className="grid grid-cols-2 gap-4">
              {[
                { label: 'Owner', value: carData.owner_name },
                { label: 'Fuel Type', value: carData.fuel_type, capitalize: true },
                { label: 'Reg. Year', value: carData.registration_year },
              ].map(({ label, value, capitalize }) => (
                <div key={label}>
                  <p className="text-gray-500 text-xs mb-0.5">{label}</p>
                  <p className={`text-white font-semibold ${capitalize ? 'capitalize' : ''}`}>{value || 'N/A'}</p>
                </div>
              ))}
            </div>

            {/* Insurance & PUC with expiry warnings */}
            <div className="grid grid-cols-2 gap-4">
              {[
                { label: 'Insurance Expiry', value: carData.insurance_expiry },
                { label: 'PUC / Pollution Expiry', value: carData.pollution_expiry },
              ].map(({ label, value }) => {
                const expired = isExpired(value)
                return (
                  <div key={label} className={`rounded-xl p-3 border ${expired ? 'bg-red-900/20 border-red-700' : 'bg-gray-800 border-gray-700'}`}>
                    <p className="text-gray-500 text-xs mb-0.5">{label}</p>
                    <p className={`font-semibold text-sm ${expired ? 'text-red-300' : 'text-green-300'}`}>
                      {value || 'Not on record'}
                    </p>
                    {expired && <p className="text-red-400 text-xs mt-0.5">⚠️ Expired — renew immediately</p>}
                  </div>
                )
              })}
            </div>

            {/* Service history */}
            {carData.service_history?.length > 0 && (
              <div className="border-t border-gray-800 pt-4">
                <p className="text-gray-400 text-sm font-semibold mb-2">🔧 Service History</p>
                <div className="space-y-2">
                  {carData.service_history.map((s) => (
                    <div key={s.id} className="bg-gray-800 rounded-xl p-3 text-sm">
                      <div className="flex justify-between mb-1">
                        <span className="text-white font-medium">{s.service_date}</span>
                        {s.odometer_reading && (
                          <span className="text-gray-400">{s.odometer_reading.toLocaleString()} km</span>
                        )}
                      </div>
                      {s.notes && <p className="text-gray-400 text-xs">{s.notes}</p>}
                      {s.next_service_due && (
                        <p className="text-blue-400 text-xs mt-1">Next service: {s.next_service_due}</p>
                      )}
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        {/* Not found reply */}
        {result && !carData && (
          <div className="bg-gray-900 border border-gray-800 rounded-2xl p-5 text-sm text-gray-300">
            <ReplyText text={result.reply} />
          </div>
        )}
      </div>
    </div>
  )
}
