import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import type { WasteVolumeData } from '@/types';

interface WasteVolumeChartProps {
  data: WasteVolumeData[];
}

export default function WasteVolumeChart({ data }: WasteVolumeChartProps) {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <BarChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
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
        />
        <Tooltip
          contentStyle={{
            backgroundColor: '#fff',
            border: '1px solid #E0E0E0',
            borderRadius: '8px',
            boxShadow: '0 4px 12px rgba(0,0,0,0.12)',
          }}
        />
        <Legend
          wrapperStyle={{ paddingTop: '10px' }}
          iconType="circle"
          iconSize={8}
        />
        <Bar dataKey="organic" name="Organic" fill="#4CAF50" radius={[2, 2, 0, 0]} />
        <Bar dataKey="plastic" name="Plastic" fill="#2196F3" radius={[2, 2, 0, 0]} />
        <Bar dataKey="paper" name="Paper" fill="#FF9800" radius={[2, 2, 0, 0]} />
        <Bar dataKey="glass" name="Glass" fill="#9C27B0" radius={[2, 2, 0, 0]} />
        <Bar dataKey="metal" name="Metal" fill="#F44336" radius={[2, 2, 0, 0]} />
      </BarChart>
    </ResponsiveContainer>
  );
}
