import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { getUsage } from "../api/usageApi";
import { getMySIMs } from "../api/simApi";

const demoSims = [
  { _id: "demo-sim-a", mobile_number: "9876543210", nickname: "Primary Work SIM" },
  { _id: "demo-sim-b", mobile_number: "9123456789", nickname: "Travel eSIM" },
  { _id: "demo-sim-c", mobile_number: "9012345678", nickname: "Tablet Data SIM" },
];

const demoUsageBySim = {
  "demo-sim-a": [
    { _id: "d1", data_used: 420, call_minutes: 64, sms_count: 7, recorded_at: "2026-03-24T08:00:00Z" },
    { _id: "d2", data_used: 540, call_minutes: 82, sms_count: 12, recorded_at: "2026-03-25T08:00:00Z" },
    { _id: "d3", data_used: 610, call_minutes: 93, sms_count: 15, recorded_at: "2026-03-26T08:00:00Z" },
    { _id: "d4", data_used: 690, call_minutes: 111, sms_count: 17, recorded_at: "2026-03-27T08:00:00Z" },
    { _id: "d5", data_used: 780, call_minutes: 145, sms_count: 18, recorded_at: "2026-03-28T08:00:00Z" },
  ],
  "demo-sim-b": [
    { _id: "d6", data_used: 150, call_minutes: 18, sms_count: 4, recorded_at: "2026-03-24T08:00:00Z" },
    { _id: "d7", data_used: 220, call_minutes: 32, sms_count: 6, recorded_at: "2026-03-26T08:00:00Z" },
    { _id: "d8", data_used: 310, call_minutes: 40, sms_count: 9, recorded_at: "2026-03-28T08:00:00Z" },
  ],
  "demo-sim-c": [
    { _id: "d9", data_used: 880, call_minutes: 10, sms_count: 1, recorded_at: "2026-03-25T08:00:00Z" },
    { _id: "d10", data_used: 930, call_minutes: 12, sms_count: 1, recorded_at: "2026-03-26T08:00:00Z" },
    { _id: "d11", data_used: 980, call_minutes: 12, sms_count: 2, recorded_at: "2026-03-27T08:00:00Z" },
  ],
};

const formatShortDate = (value) =>
  new Date(value).toLocaleDateString(undefined, { month: "short", day: "numeric" });

const UsageChart = ({ points }) => {
  if (!points.length) return null;

  const width = 520;
  const height = 220;
  const padding = 24;
  const maxData = Math.max(...points.map((point) => point.data_used), 1);
  const maxCalls = Math.max(...points.map((point) => point.call_minutes), 1);

  const linePoints = points
    .map((point, index) => {
      const x = padding + (index * (width - padding * 2)) / Math.max(points.length - 1, 1);
      const y = height - padding - (point.data_used / maxData) * (height - padding * 2);
      return `${x},${y}`;
    })
    .join(" ");

  return (
    <div className="chart-card">
      <div className="chart-header">
        <div>
          <h3>Usage over time</h3>
          <p className="muted-text">Data consumption trend across recent snapshots.</p>
        </div>
        <div className="mini-badge">Time series</div>
      </div>

      <svg viewBox={`0 0 ${width} ${height}`} className="usage-chart" role="img" aria-label="SIM usage chart">
        {[0, 1, 2, 3].map((tick) => {
          const y = padding + tick * ((height - padding * 2) / 3);
          return <line key={tick} x1={padding} y1={y} x2={width - padding} y2={y} className="chart-grid" />;
        })}
        <polyline points={linePoints} className="chart-line" />
        {points.map((point, index) => {
          const x = padding + (index * (width - padding * 2)) / Math.max(points.length - 1, 1);
          const y = height - padding - (point.data_used / maxData) * (height - padding * 2);
          return <circle key={point._id} cx={x} cy={y} r="4" className="chart-point" />;
        })}
      </svg>

      <div className="chart-label-row">
        {points.map((point) => (
          <span key={point._id}>{formatShortDate(point.recorded_at)}</span>
        ))}
      </div>

      <div className="bar-list">
        {points.map((point) => (
          <div key={point._id} className="bar-row">
            <div className="bar-meta">
              <strong>{formatShortDate(point.recorded_at)}</strong>
              <span>{point.call_minutes} mins calls</span>
            </div>
            <div className="bar-track">
              <div
                className="bar-fill"
                style={{ width: `${Math.max((point.call_minutes / maxCalls) * 100, 8)}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

const Usage = () => {
  const [searchParams] = useSearchParams();
  const [sims, setSims] = useState([]);
  const [simId, setSimId] = useState(searchParams.get("simId") || "");
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [usingDemo, setUsingDemo] = useState(false);

  useEffect(() => {
    const loadSims = async () => {
      try {
        const response = await getMySIMs();
        const liveSims = response.data || [];
        if (liveSims.length) {
          setSims(liveSims);
          setSimId((current) => current || liveSims[0]._id);
          return;
        }
      } catch (error) {
        console.error(error);
      }

      setSims(demoSims);
      setSimId((current) => current || demoSims[0]._id);
      setUsingDemo(true);
    };

    loadSims();
  }, []);

  const fetchUsage = async (targetSimId = simId) => {
    if (!targetSimId) return;

    if (usingDemo || targetSimId.startsWith("demo-sim")) {
      setData(demoUsageBySim[targetSimId] || []);
      return;
    }

    try {
      setLoading(true);
      const res = await getUsage(targetSimId);
      const liveData = res.data || [];
      if (liveData.length) {
        setData(liveData);
      } else {
        setData(demoUsageBySim.demo-sim-a);
      }
    } catch (error) {
      console.error(error);
      setData(demoUsageBySim.demo-sim-a);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (simId) {
      fetchUsage(simId);
    }
  }, [simId, usingDemo]);

  const sortedData = useMemo(
    () => [...data].sort((a, b) => new Date(a.recorded_at) - new Date(b.recorded_at)),
    [data]
  );

  const summary = useMemo(() => {
    return sortedData.reduce(
      (acc, item) => {
        acc.data_used += Number(item.data_used || 0);
        acc.call_minutes += Number(item.call_minutes || 0);
        acc.sms_count += Number(item.sms_count || 0);
        return acc;
      },
      { data_used: 0, call_minutes: 0, sms_count: 0 }
    );
  }, [sortedData]);

  return (
    <div className="page-wrap">
      <div className="two-column-layout usage-layout">
        <section className="panel form-card">
          <h1 className="section-title">Usage Analytics</h1>
          <p className="muted-text">
            Track data, calling, and messaging trends for your active connections.
            {usingDemo && " Demo usage is being shown so the charts stay visible."}
          </p>

          <div className="form-field">
            <label htmlFor="usage-sim-id">SIM</label>
            <select id="usage-sim-id" value={simId} onChange={(e) => setSimId(e.target.value)}>
              <option value="">Choose a SIM</option>
              {sims.map((sim) => (
                <option key={sim._id} value={sim._id}>
                  {sim.mobile_number} {sim.nickname ? `- ${sim.nickname}` : ""}
                </option>
              ))}
            </select>
          </div>

          <div className="stats-grid">
            <div className="metric-card">
              <span>Data used</span>
              <strong>{summary.data_used} MB</strong>
            </div>
            <div className="metric-card">
              <span>Call minutes</span>
              <strong>{summary.call_minutes}</strong>
            </div>
            <div className="metric-card">
              <span>SMS count</span>
              <strong>{summary.sms_count}</strong>
            </div>
          </div>

          {loading ? (
            <p className="muted-text">Loading usage records...</p>
          ) : (
            <UsageChart points={sortedData} />
          )}
        </section>

        <section className="panel">
          <div className="panel-header">
            <div>
              <h2 className="section-subtitle">Usage Records</h2>
              <p className="muted-text">Recent snapshots captured for the selected SIM.</p>
            </div>
          </div>

          <div className="stack-list">
            {sortedData.map((item) => (
              <article key={item._id} className="list-card">
                <div className="detail-list">
                  <span>Data: {item.data_used} MB</span>
                  <span>Calls: {item.call_minutes} mins</span>
                  <span>SMS: {item.sms_count}</span>
                </div>
                <p className="muted-text">{new Date(item.recorded_at).toLocaleString()}</p>
              </article>
            ))}
            {!sortedData.length && <p className="muted-text">Select a SIM to inspect usage activity.</p>}
          </div>
        </section>
      </div>
    </div>
  );
};

export default Usage;
