import { useRef, useEffect } from 'react'
import './AnswerContent.css'

interface AnswerContentProps {
  text: string
}

export function AnswerContent({ text }: AnswerContentProps) {
  const ref = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (!ref.current) return
    ref.current.innerHTML = ''
    const regex = /```java\n([\s\S]*?)```/g
    let lastIndex = 0
    let match: RegExpExecArray | null

    while ((match = regex.exec(text)) !== null) {
      if (match.index > lastIndex) {
        const before = text.slice(lastIndex, match.index).trim()
        if (before) {
          const p = document.createElement('p')
          p.className = 'answer-para'
          p.textContent = before
          ref.current.appendChild(p)
        }
      }
      const pre = document.createElement('pre')
      pre.className = 'code-block'
      const code = document.createElement('code')
      code.textContent = match[1]
      pre.appendChild(code)
      ref.current.appendChild(pre)
      lastIndex = match.index + match[0].length
    }

    if (lastIndex < text.length) {
      const remaining = text.slice(lastIndex).trim()
      if (remaining) {
        const p = document.createElement('p')
        p.className = 'answer-para'
        p.textContent = remaining
        ref.current.appendChild(p)
      }
    }
  }, [text])

  return <div ref={ref} className="answer-content" />
}
