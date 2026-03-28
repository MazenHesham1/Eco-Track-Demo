import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import type { RecyclingTrendData } from '@/types';

interface RecyclingTrendChartProps {
  data: RecyclingTrendData[];
}

export default function RecyclingTrendChart({ data }: RecyclingTrendChartProps) {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <LineChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#E0E0E0" vertical={false} />
        <XAxis
          dataKey="month"
          axisLine={false}
          tickLine={false}
          tick={{ fill: '#757575', fontSize: 12 }}
        />
        <YAxis
          axisLine={false}
          tickLine={false}
          tick={{ fill: '#757575', fontSize: 12 }}
          domain={[0, 100]}
          tickFormatter={(value) => `${value}%`}
        />
        <Tooltip
          contentStyle={{
            backgroundColor: '#fff',
            border: '1px solid #E0E0E0',
            borderRadius: '8px',
            boxShadow: '0 4px 12px rgba(0,0,0,0.12)',
          }}
          formatter={(value: number) => [`${value}%`, 'Recycling Rate']}
        />
        <Legend
          wrapperStyle={{ paddingTop: '10px' }}
          iconType="circle"
          iconSize={8}
        />
        <Line
          type="monotone"
          dataKey="rate"
          name="Recycling Rate (%)"
          stroke="#2196F3"
          strokeWidth={2}
          dot={{ fill: '#2196F3', strokeWidth: 2, r: 4 }}
          activeDot={{ r: 6, stroke: '#2196F3', strokeWidth: 2 }}
        />
      </LineChart>
    </ResponsiveContainer>
  );
}
