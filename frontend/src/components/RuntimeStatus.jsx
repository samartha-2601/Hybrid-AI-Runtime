import { useEffect, useState } from "react";
import axios from "axios";

function RuntimeStatus() {

  const [status, setStatus] =
    useState(null);

  useEffect(() => {

    axios
      .get("http://localhost:8000/status")
      .then((res) =>
        setStatus(res.data)
      );

  }, []);

  if (!status)
    return <p>Loading status...</p>;

  return (

    <div>

      <h2>
        Runtime Status
      </h2>

      <div className="status-grid">

        <div className="status-card">
          🟢 Ollama {status.ollama}
        </div>

        <div className="status-card">
          🟢 OpenAI {status.openai}
        </div>

        <div className="status-card">
          🟢 Anthropic {status.anthropic}
        </div>

      </div>

    </div>

  );
}

export default RuntimeStatus;