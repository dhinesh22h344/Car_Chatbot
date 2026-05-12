/**
 * Renders bot reply text with minimal markdown:
 * **bold**, bullet lines, numbered lines preserved as-is.
 */
export default function ReplyText({ text }) {
  if (!text) return null

  const lines = text.split('\n')

  return (
    <div className="space-y-1 leading-relaxed">
      {lines.map((line, i) => {
        if (!line.trim()) return <div key={i} className="h-2" />

        // Convert **word** to <strong>
        const parts = line.split(/(\*\*[^*]+\*\*)/g).map((part, j) => {
          if (part.startsWith('**') && part.endsWith('**')) {
            return <strong key={j}>{part.slice(2, -2)}</strong>
          }
          // Convert *italic* to <em>
          return part.split(/(\*[^*]+\*)/g).map((p, k) => {
            if (p.startsWith('*') && p.endsWith('*') && p.length > 2) {
              return <em key={k} className="text-blue-300">{p.slice(1, -1)}</em>
            }
            return p
          })
        })

        return <p key={i}>{parts}</p>
      })}
    </div>
  )
}
