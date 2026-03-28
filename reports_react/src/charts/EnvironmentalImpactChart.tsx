import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

type EnvironmentalImpactData = {
  month: string;
  co2Saved: number;
};

export default function EnvironmentalImpactChart({
  data,
}: {
  data: EnvironmentalImpactData[];
}) {
  return (
    <div style={{ width: "100%", height: 320 }}>
      <ResponsiveContainer width="100%" height="100%">
        <AreaChart
          data={data}
          margin={{ top: 10, right: 10, left: -20, bottom: 0 }}
        >
          <defs>
            <linearGradient id="colorCo2" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#4CAF50" stopOpacity={0.3} />
              <stop offset="95%" stopColor="#4CAF50" stopOpacity={0.05} />
            </linearGradient>
          </defs>

          <CartesianGrid strokeDasharray="3 3" stroke="#E0E0E0" vertical={false} />
          <XAxis dataKey="month" axisLine={false} tickLine={false} />

          <YAxis
            axisLine={false}
            tickLine={false}
            tickFormatter={(value) => String(value) + " tons"}
          />

          <Tooltip
            formatter={(value) => [String(value) + " tons", "CO2 Saved"]}
          />

          <Legend />

          <Area
            type="monotone"
            dataKey="co2Saved"
            name="CO2 Saved (tons)"
            stroke="#4CAF50"
            strokeWidth={2}
            fillOpacity={1}
            fill="url(#colorCo2)"
          />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
}