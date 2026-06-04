import { useEffect, useState } from "react";
import api from "../services/api";
import ProviderChart from "./ProviderChart";
import LatencyChart from "./LatencyChart";

function AnalyticsCards() {

  const [analytics, setAnalytics] = useState(null);

  useEffect(() => {
    api.get("/analytics")
      .then((res) => {
        setAnalytics(res.data);
      });
  }, []);

  if (!analytics) {
    return <h3>Loading Analytics...</h3>;
  }

  return (
    <div>

      <h2>Platform Analytics</h2>

      <div className="cards">

        <div className="card">
          <h3>Requests</h3>
          <p>{analytics.total_requests}</p>
        </div>

        <div className="card">
          <h3>Local AI</h3>
          <p>
            {analytics.cost_savings.local_requests}
          </p>
        </div>

        <div className="card">
          <h3>Savings</h3>
          <p>
            $
            {analytics.cost_savings.estimated_dollars_saved}
          </p>
        </div>

      </div>

      <ProviderChart
        analytics={analytics}
      />

      <LatencyChart
        analytics={analytics}
      />

    </div>
  );
}

export default AnalyticsCards;