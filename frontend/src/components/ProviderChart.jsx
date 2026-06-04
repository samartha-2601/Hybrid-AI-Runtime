import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend
} from "recharts";

function ProviderChart({ analytics }) {

  const usage =
    analytics.provider_usage || {};

  const data = Object.entries(
    usage
  ).map(
    ([provider, count]) => ({
      name: provider,
      value: count
    })
  );

  const COLORS = [
    "#8884d8",
    "#82ca9d",
    "#ffc658"
  ];

  return (
    <div>

      <h2>
        Provider Usage
      </h2>

      <div
        style={{
            display: "flex",
            justifyContent: "center"
        }}
    >

      <PieChart
        width={500}
        height={300}
      >

        <Pie
          data={data}
          cx="50%"
          cy="50%"
          outerRadius={100}
          dataKey="value"
          label
        >

          {data.map(
            (entry, index) => (
              <Cell
                key={index}
                fill={
                  COLORS[
                    index %
                    COLORS.length
                  ]
                }
              />
            )
          )}

        </Pie>

        <Tooltip />

        <Legend />

      </PieChart>

    </div>
    </div>
  );
}

export default ProviderChart;