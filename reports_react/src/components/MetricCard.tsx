import { motion } from 'framer-motion';
import type { LucideIcon } from 'lucide-react';

interface MetricCardProps {
  icon: LucideIcon;
  value: string;
  label?: string;
  subLabel: string;
  index: number;
}

export default function MetricCard({
  icon: Icon,
  value,
  label,
  subLabel,
  index,
}: MetricCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{
        duration: 0.5,
        delay: 0.3 + index * 0.1,
        ease: [0.4, 0, 0.2, 1],
      }}
      className="bg-white rounded-xl border border-gray-200 p-6 shadow-card hover:shadow-card-hover hover:-translate-y-0.5 transition-all duration-200"
    >
      <div className="flex items-start justify-between">
        <div>
          <p className="text-sm text-gray-500 mb-1">{label}</p>
          <p className="text-3xl font-bold text-gray-900">{value}</p>
          <p className="text-xs text-gray-400 mt-1">{subLabel}</p>
        </div>
        <div className="w-10 h-10 rounded-lg bg-eco-primary-50 flex items-center justify-center flex-shrink-0">
          <Icon className="w-5 h-5 text-eco-primary" />
        </div>
      </div>
    </motion.div>
  );
}
