import { useState } from "react";
import ChartCard from "@/components/ChartCard";
import WasteVolumeChart from "@/charts/WasteVolumeChart";
import RecyclingTrendChart from "@/charts/RecyclingTrendChart";
import WasteCompositionChart from "@/charts/WasteCompositionChart";
import EnvironmentalImpactChart from "@/charts/EnvironmentalImpactChart";

const COLORS = ["#4CAF50", "#2196F3", "#FF9800", "#9C27B0", "#F44336"];

const rangeOptions = [
  { label: "7 Days", value: "7d" },
  { label: "3 Months", value: "3m" },
  { label: "6 Months", value: "6m" },
  { label: "1 Year", value: "1y" },
];

const demoDataByRange = {
  "7d": {
    waste_by_month: [
      { month: "04 Mar", organic: 200, plastic: 120, paper: 80, glass: 40, metal: 20 },
      { month: "07 Mar", organic: 260, plastic: 140, paper: 90, glass: 50, metal: 30 },
      { month: "09 Mar", organic: 320, plastic: 180, paper: 110, glass: 60, metal: 35 },
    ],
    recycling_trend: [
      { month: "04 Mar", rate: 55 },
      { month: "07 Mar", rate: 72 },
      { month: "09 Mar", rate: 81 },
    ],
    waste_by_type: [
      { name: "Organic", value: 780, color: COLORS[0] },
      { name: "Plastic", value: 440, color: COLORS[1] },
      { name: "Paper", value: 280, color: COLORS[2] },
      { name: "Glass", value: 150, color: COLORS[3] },
      { name: "Metal", value: 85, color: COLORS[4] },
    ],
    environmental_impact: [
      { month: "04 Mar", co2Saved: 8 },
      { month: "07 Mar", co2Saved: 14 },
      { month: "09 Mar", co2Saved: 18 },
    ],
  },
  "3m": {
    waste_by_month: [
      { month: "Jan", organic: 500, plastic: 300, paper: 200, glass: 100, metal: 80 },
      { month: "Feb", organic: 600, plastic: 350, paper: 250, glass: 120, metal: 90 },
      { month: "Mar", organic: 700, plastic: 400, paper: 300, glass: 150, metal: 100 },
    ],
    recycling_trend: [
      { month: "Jan", rate: 55 },
      { month: "Feb", rate: 63 },
      { month: "Mar", rate: 72 },
    ],
    waste_by_type: [
      { name: "Organic", value: 1800, color: COLORS[0] },
      { name: "Plastic", value: 1050, color: COLORS[1] },
      { name: "Paper", value: 750, color: COLORS[2] },
      { name: "Glass", value: 370, color: COLORS[3] },
      { name: "Metal", value: 270, color: COLORS[4] },
    ],
    environmental_impact: [
      { month: "Jan", co2Saved: 10 },
      { month: "Feb", co2Saved: 15 },
      { month: "Mar", co2Saved: 18 },
    ],
  },
  "6m": {
    waste_by_month: [
      { month: "Oct", organic: 420, plastic: 220, paper: 160, glass: 80, metal: 60 },
      { month: "Nov", organic: 460, plastic: 260, paper: 180, glass: 90, metal: 70 },
      { month: "Dec", organic: 480, plastic: 290, paper: 190, glass: 95, metal: 75 },
      { month: "Jan", organic: 500, plastic: 300, paper: 200, glass: 100, metal: 80 },
      { month: "Feb", organic: 600, plastic: 350, paper: 250, glass: 120, metal: 90 },
      { month: "Mar", organic: 700, plastic: 400, paper: 300, glass: 150, metal: 100 },
    ],
    recycling_trend: [
      { month: "Oct", rate: 48 },
      { month: "Nov", rate: 52 },
      { month: "Dec", rate: 58 },
      { month: "Jan", rate: 61 },
      { month: "Feb", rate: 68 },
      { month: "Mar", rate: 76 },
    ],
    waste_by_type: [
      { name: "Organic", value: 3160, color: COLORS[0] },
      { name: "Plastic", value: 1820, color: COLORS[1] },
      { name: "Paper", value: 1280, color: COLORS[2] },
      { name: "Glass", value: 635, color: COLORS[3] },
      { name: "Metal", value: 475, color: COLORS[4] },
    ],
    environmental_impact: [
      { month: "Oct", co2Saved: 7 },
      { month: "Nov", co2Saved: 9 },
      { month: "Dec", co2Saved: 11 },
      { month: "Jan", co2Saved: 13 },
      { month: "Feb", co2Saved: 17 },
      { month: "Mar", co2Saved: 22 },
    ],
  },
  "1y": {
    waste_by_month: [
      { month: "Apr", organic: 300, plastic: 180, paper: 120, glass: 60, metal: 40 },
      { month: "May", organic: 340, plastic: 190, paper: 130, glass: 65, metal: 45 },
      { month: "Jun", organic: 360, plastic: 210, paper: 140, glass: 70, metal: 50 },
      { month: "Jul", organic: 380, plastic: 220, paper: 150, glass: 75, metal: 55 },
      { month: "Aug", organic: 390, plastic: 230, paper: 155, glass: 78, metal: 58 },
      { month: "Sep", organic: 410, plastic: 240, paper: 158, glass: 79, metal: 59 },
      { month: "Oct", organic: 420, plastic: 220, paper: 160, glass: 80, metal: 60 },
      { month: "Nov", organic: 460, plastic: 260, paper: 180, glass: 90, metal: 70 },
      { month: "Dec", organic: 480, plastic: 290, paper: 190, glass: 95, metal: 75 },
      { month: "Jan", organic: 500, plastic: 300, paper: 200, glass: 100, metal: 80 },
      { month: "Feb", organic: 600, plastic: 350, paper: 250, glass: 120, metal: 90 },
      { month: "Mar", organic: 700, plastic: 400, paper: 300, glass: 150, metal: 100 },
    ],
    recycling_trend: [
      { month: "Apr", rate: 40 },
      { month: "May", rate: 43 },
      { month: "Jun", rate: 46 },
      { month: "Jul", rate: 49 },
      { month: "Aug", rate: 51 },
      { month: "Sep", rate: 53 },
      { month: "Oct", rate: 56 },
      { month: "Nov", rate: 60 },
      { month: "Dec", rate: 64 },
      { month: "Jan", rate: 68 },
      { month: "Feb", rate: 72 },
      { month: "Mar", rate: 78 },
    ],
    waste_by_type: [
      { name: "Organic", value: 5340, color: COLORS[0] },
      { name: "Plastic", value: 3090, color: COLORS[1] },
      { name: "Paper", value: 2133, color: COLORS[2] },
      { name: "Glass", value: 1062, color: COLORS[3] },
      { name: "Metal", value: 782, color: COLORS[4] },
    ],
    environmental_impact: [
      { month: "Apr", co2Saved: 5 },
      { month: "May", co2Saved: 6 },
      { month: "Jun", co2Saved: 7 },
      { month: "Jul", co2Saved: 8 },
      { month: "Aug", co2Saved: 9 },
      { month: "Sep", co2Saved: 10 },
      { month: "Oct", co2Saved: 12 },
      { month: "Nov", co2Saved: 13 },
      { month: "Dec", co2Saved: 15 },
      { month: "Jan", co2Saved: 17 },
      { month: "Feb", co2Saved: 20 },
      { month: "Mar", co2Saved: 24 },
    ],
  },
};

type RangeKey = "7d" | "3m" | "6m" | "1y";

export default function Charts() {
  const [range, setRange] = useState<RangeKey>("3m");

  const currentData = demoDataByRange[range];

  const totalWasteCollected = currentData.waste_by_month.reduce(
    (sum, item) => sum + item.organic + item.plastic + item.paper + item.glass + item.metal,
    0
  );

  const recyclingRate =
    currentData.recycling_trend.length > 0
      ? currentData.recycling_trend[currentData.recycling_trend.length - 1].rate
      : 0;

  const activeWasteTypes = currentData.waste_by_type.length;

  return (
    <section>
      {/* Range Buttons */}
      <div className="mb-6 flex flex-wrap gap-2">
        {rangeOptions.map((option) => (
          <button
            key={option.value}
            onClick={() => setRange(option.value as RangeKey)}
            className={`px-4 py-2 rounded-lg border transition ${
              range === option.value
                ? "bg-green-600 text-white border-green-600"
                : "bg-white text-gray-700 border-gray-300"
            }`}
          >
            {option.label}
          </button>
        ))}
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-3 gap-4 mb-6">
        <div className="bg-white border border-gray-200 rounded-xl p-4">
          <p className="text-sm text-gray-500 mb-1">Total Waste Collected</p>
          <p className="text-2xl font-bold text-gray-800">{totalWasteCollected.toLocaleString()} kg</p>
        </div>
        <div className="bg-white border border-gray-200 rounded-xl p-4">
          <p className="text-sm text-gray-500 mb-1">Recycling Rate</p>
          <p className="text-2xl font-bold text-green-600">{recyclingRate}%</p>
        </div>
        <div className="bg-white border border-gray-200 rounded-xl p-4">
          <p className="text-sm text-gray-500 mb-1">Waste Types Tracked</p>
          <p className="text-2xl font-bold text-gray-800">{activeWasteTypes}</p>
        </div>
      </div>

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <ChartCard title="Waste by Month" subtitle="Demo Data" delay={0}>
          <WasteVolumeChart data={currentData.waste_by_month} />
        </ChartCard>

        <ChartCard title="Recycling Rate Trend" subtitle="Demo Data" delay={0.1}>
          <RecyclingTrendChart data={currentData.recycling_trend} />
        </ChartCard>

        <ChartCard title="Waste by Type" subtitle="Demo Data" delay={0.2}>
          <WasteCompositionChart data={currentData.waste_by_type} />
        </ChartCard>

        <ChartCard title="Environmental Impact" subtitle="Demo Data" delay={0.3}>
          <EnvironmentalImpactChart data={currentData.environmental_impact} />
        </ChartCard>
      </div>
    </section>
  );
}