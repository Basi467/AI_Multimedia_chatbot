import { useState, useRef } from "react";
import axios from "axios";

import ChatSection from "./components/chatsection";
import UploadSection from "./components/uploadsection";

function App() {

  const [file, setFile] = useState(null);
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");
  const [mediaUrl, setMediaUrl] = useState("");
  const [summary, setSummary] = useState("");

  const audioRef = useRef(null);

  const handleFileChange = (event) => {
    setFile(event.target.files[0]);
  };

  const uploadFile = async () => {

    if (!file) {
      setStatus("Please select a file to upload");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();
      formData.append("file", file);

      await axios.post(
        "http://localhost:8000/upload",
        formData
      );

      setStatus("File uploaded successfully");
      const summaryResponse = await axios.get(
        "http://localhost:8000/summary"
      );
      setSummary(summaryResponse.data.summary);

      setMediaUrl(
        `http://localhost:8000/sample_data/${file.name}`
      );

    } catch (error) {

      console.error(error);
      setStatus("Error uploading file");

    } finally {

      setLoading(false);

    }
  };

  const askQuestion = async () => {

    if (!query.trim()) {
      setStatus("Please enter a question");
      return;
    }

    try {

      setLoading(true);

      const response = await axios.post(
        "http://localhost:8000/chat",
        { query }
      );
      console.log(response.data)
      setMessages((prev) => [
        ...prev,
        {
          question: query,
          answer: response.data.answer,
          results: response.data.results
        }
      ]);

      setQuery("");
      setStatus("");

    } catch (error) {

      console.error("Error asking question:", error);
      setStatus("Error asking question");

    } finally {

      setLoading(false);

    }
  };

  const seekAudio = (time) => {

    if (audioRef.current) {

      audioRef.current.currentTime = time;
      audioRef.current.play();

    }
  };

  return (
    

    <div className="app-container">

      <h1 className="title">
        AI PDF & Video Chatbot
      </h1>

      {status && (
        <p className="status-text">
          {status}
        </p>
      )}

      <UploadSection
        handleFileChange={handleFileChange}
        uploadFile={uploadFile}
        loading={loading}
      />
      {summary && (

  <div className="summary-box">

    <h2>
      Summary
    </h2>

    <p>
      {summary}
    </p>

  </div>

)}
      {mediaUrl && (

        file?.type.startsWith("video/")
        ? (

          <video
            ref={audioRef}
            controls
            src={mediaUrl}
            className="audio-player"
          />

        ) : (

          <audio
            ref={audioRef}
            controls
            src={mediaUrl}
            className="audio-player"
          />

        )

      )}

      <ChatSection
        query={query}
        setQuery={setQuery}
        askQuestion={askQuestion}
        loading={loading}
        messages={messages}
        seekAudio={seekAudio}
      />

    </div>
  );
}

export default App;