import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid
} from "recharts";

function LatencyChart({ analytics }) {

  const latency =
    analytics.average_latency_ms || {};

  const data = Object.entries(
    latency
  ).map(
    ([provider, value]) => ({
      provider,
      latency:
        Math.round(value)
    })
  );

  return (
    <div>

      <h2>
        Average Latency (ms)
      </h2>

      <div
        style={{
            display: "flex",
            justifyContent: "center"
        }}
    >

      <BarChart
        width={600}
        height={300}
        data={data}
      >

        <CartesianGrid
          stroke="#334155"
          strokeDasharray="3 3"
        />

        <XAxis
          dataKey="provider"
          stroke="#ffffff"
        />

        <YAxis />

        <Tooltip />

        <Bar
          dataKey="latency"
          fill="#82ca9d"
        />

      </BarChart>

    </div>
    </div>
  );
}

export default LatencyChart;