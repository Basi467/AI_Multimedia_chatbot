function MessageCard({ question, answer, results, seekAudio }) {
  console.log(results[0])

  return (

  <div className="message-card">

    <div className="question-section">

      <p className="message-label">
        You
      </p>

      <p className="question-text">
        {question}
      </p>

    </div>

    <div className="answer-section">

      <p className="message-label">
        AI
      </p>

      <p className="answer-text">
        {answer}
      </p>

      <div className="timestamp-container">

        {results?.map((result, index) => {

          if (
            typeof result === "object" &&
            result.start !== undefined
          ) {

            return (

              <button
                key={index}
                className="timestamp-button"
                onClick={() => seekAudio(result.start)}
              >

                {Math.floor(result.start)}s
                -
                {Math.floor(result.end)}s

              </button>

            );

          }

          return null;

        })}

      </div>
    </div>

  </div>

)

}

export default MessageCard