export interface MetricData {
  icon: string;
  value: string;
  label?: string;
  subLabel: string;
}

export interface WasteVolumeData {
  month: string;
  organic: number;
  plastic: number;
  paper: number;
  glass: number;
  metal: number;
}

export interface RecyclingTrendData {
  month: string;
  rate: number;
}

export interface WasteCompositionData {
  name: string;
  value: number;
  color: string;
}

export interface EnvironmentalImpactData {
  month: string;
  co2Saved: number;
}

export interface ActivityData {
  date: string;
  wasteType: string;
  quantity: number;
  location: string;
  status: 'collected' | 'recycled' | 'in-progress';
}
