import AnalyticsCards from "./components/AnalyticsCards";
import AgentPlayground from "./components/AgentPlayground";
import RuntimeStatus from "./components/RuntimeStatus";

function App() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>Hybrid AI Runtime Dashboard</h1>

      <AnalyticsCards />

      <RuntimeStatus />

      <hr />

      <AgentPlayground />
    </div>
  );
}

export default App;