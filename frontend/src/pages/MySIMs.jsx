import { Link } from "react-router-dom";
import { useEffect, useMemo, useState } from "react";
import { getMySIMs } from "../api/simApi";
import { getRechargeRequests } from "../api/rechargeApi";

const demoSims = [
  {
    _id: "demo-sim-a",
    mobile_number: "9876543210",
    status: "active",
    nickname: "Primary Work SIM",
    circle: "Chennai",
    user_id: "cust-demo-001",
    activated_by: "agent-demo-001",
  },
  {
    _id: "demo-sim-b",
    mobile_number: "9123456789",
    status: "active",
    nickname: "Travel eSIM",
    circle: "Bengaluru",
    user_id: "cust-demo-001",
    activated_by: "agent-demo-001",
  },
  {
    _id: "demo-sim-c",
    mobile_number: "9012345678",
    status: "active",
    nickname: "Tablet Data SIM",
    circle: "Hyderabad",
    user_id: "cust-demo-001",
    activated_by: "agent-demo-001",
  },
];

const MySIMs = () => {
  const [sims, setSims] = useState([]);
  const [requests, setRequests] = useState([]);
  const [loading, setLoading] = useState(true);
  const [usingDemo, setUsingDemo] = useState(false);

  useEffect(() => {
    const load = async () => {
      try {
        const [simsResponse, requestsResponse] = await Promise.all([
          getMySIMs(),
          getRechargeRequests(),
        ]);
        const liveSims = simsResponse.data || [];
        if (liveSims.length) {
          setSims(liveSims);
          setRequests(requestsResponse.data || []);
          return;
        }
      } catch (error) {
        console.error(error);
      }

      setSims(demoSims);
      setRequests([]);
      setUsingDemo(true);
    };

    load().finally(() => setLoading(false));
  }, []);

  const requestCounts = useMemo(() => {
    return requests.reduce((acc, request) => {
      acc[request.sim_id] = (acc[request.sim_id] || 0) + 1;
      return acc;
    }, {});
  }, [requests]);

  return (
    <div className="page-wrap">
      <div className="panel">
        <div className="panel-header">
          <div>
            <h1 className="section-title">My SIMs</h1>
            <p className="muted-text">
              Monitor active connections, recharge readiness, and request activity.
              {usingDemo && " Demo SIMs are being shown for a fuller preview."}
            </p>
          </div>
          <div className="mini-badge">{sims.length} active lines</div>
        </div>

        {loading ? (
          <p className="muted-text">Loading SIM portfolio...</p>
        ) : (
          <div className="cards-grid">
            {sims.map((sim) => (
              <article key={sim._id} className="card">
                <div className="card-topline">
                  <span className="mini-badge">{sim.circle || "National"}</span>
                  <span className="status-pill status-approved">{sim.status}</span>
                </div>
                <h3>{sim.nickname || "Connected SIM"}</h3>
                <p className="plan-price">{sim.mobile_number}</p>
                <p className="muted-text">Recharge requests raised: {requestCounts[sim._id] || 0}</p>

                <div className="detail-list">
                  <span>User ID: {sim.user_id}</span>
                  <span>Activated by: {sim.activated_by}</span>
                </div>

                <div className="action-row">
                  <Link to={`/usage?simId=${sim._id}`} className="button-secondary inline-link-button">
                    View usage
                  </Link>
                  <Link to={`/recharge?simId=${sim._id}`} className="button-primary inline-link-button">
                    Request recharge
                  </Link>
                </div>
              </article>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default MySIMs;
