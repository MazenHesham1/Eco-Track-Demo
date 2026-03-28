import { useEffect, useState } from "react";
import { Trash2, RefreshCw, MapPin } from "lucide-react";

const METRIC_CONFIG = [
  {
    icon: Trash2,
    label: "Waste Collected",
    key: "total_requests",
    format: (v: number) => `${v.toLocaleString()} kg`,
    subLabel: "Past 30 days",
    accent: "#4ade80",
  },
  {
    icon: RefreshCw,
    label: "Waste Diversion",
    key: "waste_diversion",
    format: (v: number) => `${v.toFixed(1)}%`,
    subLabel: "Achieved this month",
    accent: "#60a5fa",
  },
  {
    icon: MapPin,
    label: "Active Users",
    key: "total_users",
    format: (v: number) => `${v}`,
    subLabel: "Currently operating",
    accent: "#f472b6",
  },
];

function MetricCard({
  icon: Icon,
  label,
  value,
  subLabel,
  accent,
  index,
  loading,
}: {
  icon: React.ElementType;
  label: string;
  value: string;
  subLabel: string;
  accent: string;
  index: number;
  loading: boolean;
}) {
  return (
    <div
      style={{
        animationDelay: `${index * 120}ms`,
        borderTop: `3px solid ${accent}`,
      }}
      className="metric-card"
    >
      <div className="card-header">
        <span className="label">{label}</span>
        <div className="icon-wrap" style={{ color: accent }}>
          <Icon size={18} strokeWidth={2} />
        </div>
      </div>
      <div className={`value ${loading ? "skeleton" : ""}`}>
        {loading ? "" : value}
      </div>
      <div className="sub-label">{subLabel}</div>

      <style>{`
        .metric-card {
          background: #0f172a;
          border-radius: 12px;
          padding: 24px;
          display: flex;
          flex-direction: column;
          gap: 8px;
          opacity: 0;
          transform: translateY(16px);
          animation: slideUp 0.5s ease forwards;
          position: relative;
          overflow: hidden;
        }
        .metric-card::after {
          content: '';
          position: absolute;
          inset: 0;
          background: radial-gradient(ellipse at top left, rgba(255,255,255,0.03), transparent 70%);
          pointer-events: none;
        }
        @keyframes slideUp {
          to { opacity: 1; transform: translateY(0); }
        }
        .card-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
        }
        .label {
          font-size: 11px;
          font-weight: 600;
          letter-spacing: 0.1em;
          text-transform: uppercase;
          color: #64748b;
          font-family: 'DM Mono', monospace;
        }
        .icon-wrap {
          width: 32px;
          height: 32px;
          border-radius: 8px;
          background: rgba(255,255,255,0.05);
          display: flex;
          align-items: center;
          justify-content: center;
        }
        .value {
          font-size: 36px;
          font-weight: 700;
          color: #f1f5f9;
          font-family: 'DM Mono', monospace;
          letter-spacing: -0.02em;
          min-height: 44px;
        }
        .value.skeleton {
          background: #1e293b;
          border-radius: 6px;
          width: 60%;
          animation: pulse 1.4s ease infinite;
        }
        @keyframes pulse {
          0%, 100% { opacity: 1; }
          50% { opacity: 0.4; }
        }
        .sub-label {
          font-size: 12px;
          color: #475569;
          font-family: 'DM Sans', sans-serif;
        }
      `}</style>
    </div>
  );
}

export default function MetricsSection() {
  const [data, setData] = useState<Record<string, number>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  useEffect(() => {
    fetch("/api/reports/")
      .then((res) => {
        if (!res.ok) throw new Error("Failed");
        return res.json();
      })
      .then((json) => {
        setData(json);
        setLoading(false);
      })
      .catch(() => {
        setError(true);
        setLoading(false);
      });
  }, []);

  return (
    <>
      <link
        href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;600&family=DM+Sans:wght@400;500&display=swap"
        rel="stylesheet"
      />
      <section className="metrics-section">

        {/* Section Title */}
        <div className="section-title-wrap">
          <h2 className="section-title">Key Metrics</h2>
          <p className="section-subtitle">Live overview of waste management performance</p>
        </div>

        {error && (
          <p className="error-msg">Could not load metrics — check your API.</p>
        )}

        <div className="grid">
          {METRIC_CONFIG.map((m, i) => (
            <MetricCard
              key={m.key}
              icon={m.icon}
              label={m.label}
              value={m.format(data[m.key] ?? 0)}
              subLabel={m.subLabel}
              accent={m.accent}
              index={i}
              loading={loading}
            />
          ))}
        </div>

        <style>{`
          .metrics-section {
            padding: 32px 16px;
            background: #020817;
            min-height: 100px;
          }
          .section-title-wrap {
            max-width: 1024px;
            margin: 0 auto 24px;
          }
          .section-title {
            font-size: 24px;
            font-weight: 700;
            color: #f1f5f9;
            font-family: 'DM Sans', sans-serif;
            letter-spacing: -0.02em;
            margin-bottom: 4px;
          }
          .section-subtitle {
            font-size: 14px;
            color: #475569;
            font-family: 'DM Sans', sans-serif;
          }
          .grid {
            max-width: 1024px;
            margin: 0 auto;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 16px;
          }
          .error-msg {
            text-align: center;
            color: #f87171;
            font-size: 13px;
            margin-bottom: 16px;
            font-family: 'DM Sans', sans-serif;
          }
        `}</style>
      </section>
    </>
  );
}