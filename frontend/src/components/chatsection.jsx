import MessageCard from "./MessageCard"

function ChatSection({
  query,
  setQuery,
  askQuestion,
  loading,
  messages,
  seekAudio
}) {

  return (

    <div>

      <input
        type="text"
        placeholder="Ask a question..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        className="question-input"
      />

      <button
        onClick={askQuestion}
        disabled={loading}
        className="button"
      >
        Ask
      </button>

      {loading && (
        <p className="loading-text">
          Thinking...
        </p>
      )}

      <div className="chat-container">

        {messages.map((message, index) => (

          <MessageCard
            key={index}
            question={message.question}
            answer={message.answer}
            results={message.results}
            seekAudio={seekAudio}
          />

        ))}

      </div>

    </div>

  )

}

export default ChatSection