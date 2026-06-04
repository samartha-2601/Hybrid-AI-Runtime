import { useState } from "react";
import api from "../services/api";

function AgentPlayground() {

  const [task, setTask] = useState("");

  const [result, setResult] = useState(null);

  const runAgent = async () => {

    const response = await api.post(
      "/agent",
      {
        task
      }
    );

    setResult(response.data);
  };

  return (
    <div>

      <h2>Agent Playground</h2>

      <textarea
        rows="5"
        cols="80"
        value={task}
        onChange={(e) =>
          setTask(e.target.value)
        }
      />

      <br />

      <button onClick={runAgent}>
        Run Agent
      </button>

      {result && (

        <div
            style={{
            marginTop: "30px",
            textAlign: "left",
            maxWidth: "1000px",
            marginLeft: "auto",
            marginRight: "auto"
            }}
        >

            <h2>Agent Execution Trace</h2>

            <div className="card">

            <h3>Provider</h3>

            <p>
                {result.provider_selected}
            </p>

            <h3>Tool Selected</h3>

            <p>
                {result.tool_selected}
            </p>

            <h3>Generated Plan</h3>

            <pre>
                {result.generated_plan}
            </pre>

            <h3>Step Results</h3>

            {
                result.step_results?.map(
                    (item, index) => (

                    <div
                        key={index}
                        className="step-card"
                    >

                        <h4>
                        Step {index + 1}
                        </h4>

                        <p>
                        {item.step}
                        </p>

                        <pre>
                        {item.result}
                        </pre>

                    </div>

                    )
                )
                }

            <h3>Final Response</h3>

            <div className="response-card">
                {result.response}
            </div>

            </div>

        </div>

        )}

    </div>
  );
}

export default AgentPlayground;