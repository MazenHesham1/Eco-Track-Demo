import { motion } from 'framer-motion';
import { Badge } from '@/components/ui/badge';
import { Trash2, RefreshCw, MapPin } from 'lucide-react';
import type { ActivityData } from '@/types';

interface ActivitiesTableProps {
  data: ActivityData[];
}

const statusStyles = {
  collected: 'bg-eco-primary-50 text-eco-primary-dark hover:bg-eco-primary-50',
  recycled: 'bg-blue-50 text-blue-700 hover:bg-blue-50',
  'in-progress': 'bg-orange-50 text-orange-700 hover:bg-orange-50',
};

const statusLabels = {
  collected: 'Collected',
  recycled: 'Recycled',
  'in-progress': 'In Progress',
};

// Calculate totals from activities data
function calculateTotals(data: ActivityData[]) {
  const totalWaste = data.reduce((sum, item) => sum + item.quantity, 0);
  const recycledCount = data.filter((item) => item.status === 'recycled').length;
  const activeCount = data.filter((item) => item.status === 'in-progress').length;
  const overallRecycling = data.length > 0 ? Math.round((recycledCount / data.length) * 100) : 0;

  return {
    totalWaste,
    overallRecycling,
    activeCount,
  };
}

export default function ActivitiesTable({ data }: ActivitiesTableProps) {
  const totals = calculateTotals(data);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: '-50px' }}
      transition={{ duration: 0.6, ease: [0.4, 0, 0.2, 1] }}
      className="bg-white rounded-xl border border-gray-200 shadow-card overflow-hidden"
    >
      {/* Header with Title */}
      <div className="p-6 border-b border-gray-200">
        <h3 className="text-lg font-semibold text-gray-900">Recent Activities</h3>
        <p className="text-sm text-gray-500">
          Overview of latest waste collection and recycling actions from Django Admin.
        </p>
      </div>

      {/* Totals Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 p-6 bg-gray-50 border-b border-gray-200">
        {/* Total Waste */}
        <div className="flex items-center gap-4 bg-white rounded-lg p-4 border border-gray-200">
          <div className="w-10 h-10 rounded-lg bg-eco-primary-50 flex items-center justify-center flex-shrink-0">
            <Trash2 className="w-5 h-5 text-eco-primary" />
          </div>
          <div>
            <p className="text-xs text-gray-500 uppercase tracking-wide">Total Waste</p>
            <p className="text-xl font-bold text-gray-900">{totals.totalWaste.toLocaleString()} kg</p>
          </div>
        </div>

        {/* Overall Recycling */}
        <div className="flex items-center gap-4 bg-white rounded-lg p-4 border border-gray-200">
          <div className="w-10 h-10 rounded-lg bg-blue-50 flex items-center justify-center flex-shrink-0">
            <RefreshCw className="w-5 h-5 text-blue-600" />
          </div>
          <div>
            <p className="text-xs text-gray-500 uppercase tracking-wide">Overall Recycling</p>
            <p className="text-xl font-bold text-gray-900">{totals.overallRecycling}%</p>
          </div>
        </div>

        {/* Active */}
        <div className="flex items-center gap-4 bg-white rounded-lg p-4 border border-gray-200">
          <div className="w-10 h-10 rounded-lg bg-orange-50 flex items-center justify-center flex-shrink-0">
            <MapPin className="w-5 h-5 text-orange-600" />
          </div>
          <div>
            <p className="text-xs text-gray-500 uppercase tracking-wide">Active</p>
            <p className="text-xl font-bold text-gray-900">{totals.activeCount}</p>
          </div>
        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-gray-200">
              <th className="px-6 py-3 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
                Date
              </th>
              <th className="px-6 py-3 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
                Waste Type
              </th>
              <th className="px-6 py-3 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
                Quantity (kg)
              </th>
              <th className="px-6 py-3 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
                Location
              </th>
              <th className="px-6 py-3 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider">
                Status
              </th>
            </tr>
          </thead>
          <tbody>
            {data.map((activity, index) => (
              <tr
                key={index}
                className="border-b border-gray-100 last:border-b-0 hover:bg-gray-50 transition-colors duration-150"
              >
                <td className="px-6 py-4 text-sm text-gray-900">{activity.date}</td>
                <td className="px-6 py-4 text-sm text-gray-900">{activity.wasteType}</td>
                <td className="px-6 py-4 text-sm text-gray-900">{activity.quantity}</td>
                <td className="px-6 py-4 text-sm text-gray-500">{activity.location}</td>
                <td className="px-6 py-4">
                  <Badge
                    className={`${statusStyles[activity.status]} rounded-full px-3 py-1 text-xs font-medium border-0`}
                  >
                    {statusLabels[activity.status]}
                  </Badge>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </motion.div>
  );
}
