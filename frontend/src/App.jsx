import { useState } from 'react'

function App() {
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')

  async function askQuestion() {
    const response = await fetch('http://127.0.0.1:8000/ask', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        question: question,
      }),
    })

    const data = await response.json()

    setAnswer(data.answer)
  }

  return (
    <div>
      <input
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
        placeholder="Ask question"
      />

      <button onClick={askQuestion}>
        Ask
      </button>

      <p>{answer}</p>
    </div>
  )
}

export default App