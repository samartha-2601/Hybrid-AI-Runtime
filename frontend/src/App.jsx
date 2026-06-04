import AnalyticsCards from "./components/AnalyticsCards";
import AgentPlayground from "./components/AgentPlayground";

function App() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>Hybrid AI Runtime Dashboard</h1>

      <AnalyticsCards />

      <hr />

      <AgentPlayground />
    </div>
  );
}

export default App;