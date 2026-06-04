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

      <center>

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

      </center>

      {result && (

        <div
          style={{
            marginTop: "40px",
            maxWidth: "1100px",
            marginLeft: "auto",
            marginRight: "auto"
          }}
        >

          <h2>Agent Execution Trace</h2>

          {/* Execution Summary */}

          <div className="execution-summary">

            <div className="summary-card">
              <h3>Provider</h3>

              <span
                className={`provider-badge ${result.provider_selected}`}
              >
                {result.provider_selected}
              </span>

            </div>

            <div className="summary-card">
              <h3>Tool</h3>

              <p>
                {result.tool_selected}
              </p>

            </div>

            <div className="summary-card">
              <h3>Deployment</h3>

              <p>
                {result.deployment}
              </p>

            </div>

            <div className="summary-card">
              <h3>Cost</h3>

              <p>
                ${result.estimated_cost}
              </p>

            </div>

          </div>

          {/* Routing Card */}

          <div className="routing-card">

            <h3>Routing Decision</h3>

            <p>
              Reason:
              {" "}
              <strong>
                {result.routing_reason}
              </strong>
            </p>

            <p>
              Deployment:
              {" "}
              <strong>
                {result.deployment}
              </strong>
            </p>

          </div>

          {/* Plan */}

          <div className="card">

            <h3>Generated Plan</h3>

            <div className="plan-section">

              {
                result.generated_plan
                  ?.split("\n")
                  .filter(
                    step => step.trim()
                  )
                  .map(
                    (step, index) => (

                      <div
                        key={index}
                        className="plan-step"
                      >
                        ✅ {step}
                      </div>

                    )
                  )
              }

            </div>

          </div>

          {/* Step Results */}

          <div className="card">

            <h3>Step Results</h3>

            {
              result.step_results?.map(
                (item, index) => (

                  <details
                    key={index}
                    className="step-card"
                  >

                    <summary>
                      Step {index + 1}
                    </summary>

                    <div
                      className="step-content"
                    >

                      <h4>
                        {item.step}
                      </h4>

                      <pre>
                        {
                            typeof item.result === "object"
                            ? JSON.stringify(
                                item.result,
                                null,
                                2
                                )
                            : item.result
                        }
                        </pre>

                    </div>

                  </details>

                )
              )
            }

          </div>

          {/* Final Response */}

          <div className="card">

            <h3>Final Response</h3>

            <div className="response-card">

              <pre>
                {result.response}
              </pre>

            </div>

          </div>

        </div>

      )}

    </div>
  );
}

export default AgentPlayground;