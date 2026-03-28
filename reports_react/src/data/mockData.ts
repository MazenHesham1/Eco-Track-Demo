import type {
  WasteVolumeData,
  RecyclingTrendData,
  WasteCompositionData,
  EnvironmentalImpactData,
  ActivityData,
} from '@/types';

export const wasteVolumeData: WasteVolumeData[] = [
  { month: 'Jan', organic: 320, plastic: 180, paper: 150, glass: 80, metal: 60 },
  { month: 'Feb', organic: 340, plastic: 200, paper: 170, glass: 90, metal: 70 },
  { month: 'Mar', organic: 380, plastic: 220, paper: 190, glass: 100, metal: 80 },
  { month: 'Apr', organic: 420, plastic: 250, paper: 210, glass: 110, metal: 90 },
  { month: 'May', organic: 450, plastic: 280, paper: 230, glass: 120, metal: 100 },
  { month: 'Jun', organic: 480, plastic: 300, paper: 250, glass: 130, metal: 110 },
];

export const recyclingTrendData: RecyclingTrendData[] = [
  { month: 'Jan', rate: 55 },
  { month: 'Feb', rate: 58 },
  { month: 'Mar', rate: 62 },
  { month: 'Apr', rate: 67 },
  { month: 'May', rate: 72 },
  { month: 'Jun', rate: 75 },
];

export const wasteCompositionData: WasteCompositionData[] = [
  { name: 'Organic', value: 42, color: '#4CAF50' },
  { name: 'Plastic', value: 24, color: '#2196F3' },
  { name: 'Paper', value: 18, color: '#FF9800' },
  { name: 'Glass', value: 10, color: '#9C27B0' },
  { name: 'Metal', value: 6, color: '#F44336' },
];

export const environmentalImpactData: EnvironmentalImpactData[] = [
  { month: 'Jan', co2Saved: 85 },
  { month: 'Feb', co2Saved: 98 },
  { month: 'Mar', co2Saved: 120 },
  { month: 'Apr', co2Saved: 145 },
  { month: 'May', co2Saved: 175 },
  { month: 'Jun', co2Saved: 210 },
];

export const activitiesData: ActivityData[] = [
  {
    date: '2024-07-29',
    wasteType: 'Mixed Recyclables',
    quantity: 150,
    location: 'Central Park',
    status: 'collected',
  },
  {
    date: '2024-07-28',
    wasteType: 'Organic Waste',
    quantity: 80,
    location: 'Market Street',
    status: 'in-progress',
  },
  {
    date: '2024-07-27',
    wasteType: 'Plastic Bottles',
    quantity: 60,
    location: 'Residential Area A',
    status: 'recycled',
  },
  {
    date: '2024-07-26',
    wasteType: 'Glass & Metal',
    quantity: 95,
    location: 'Industrial Zone',
    status: 'collected',
  },
  {
    date: '2024-07-25',
    wasteType: 'Paper & Cardboard',
    quantity: 120,
    location: 'Office District',
    status: 'recycled',
  },
];
