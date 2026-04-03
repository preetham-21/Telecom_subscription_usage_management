import { useEffect, useMemo, useState } from "react";
import { getAdminOverview } from "../api/adminApi";
import {
  approveRechargeRequest,
  rejectRechargeRequest,
  rechargeSIM,
} from "../api/rechargeApi";
import { formatCurrency } from "../utils/fromatCurrency";
import { formatDate } from "../utils/formatDate";

const AdminDashboard = () => {
  const [overview, setOverview] = useState({
    metrics: {},
    users: [],
    sims: [],
    plans: [],
    usage: [],
    recharge_requests: [],
    recharges: [],
  });
  const [loading, setLoading] = useState(true);
  const [planSelection, setPlanSelection] = useState({});

  const loadOverview = async () => {
    try {
      const response = await getAdminOverview();
      setOverview(response.data || {});
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadOverview();
  }, []);

  const customerUsers = useMemo(
    () => (overview.users || []).filter((user) => user.role === "customer"),
    [overview.users]
  );

  const pendingRequests = useMemo(
    () => (overview.recharge_requests || []).filter((request) => request.status === "pending"),
    [overview.recharge_requests]
  );

  const handleDirectRecharge = async (simId) => {
    const planId = planSelection[simId];
    if (!planId) {
      alert("Choose a package before recharging.");
      return;
    }
    try {
      await rechargeSIM({ sim_id: simId, plan_id: planId });
      await loadOverview();
      alert("Customer recharged successfully.");
    } catch (error) {
      alert(error.response?.data?.detail || "Unable to recharge customer.");
    }
  };

  const handleDecision = async (requestId, action) => {
    try {
      if (action === "approve") {
        await approveRechargeRequest(requestId, "Approved by admin dashboard");
      } else {
        await rejectRechargeRequest(requestId, "Rejected from admin dashboard");
      }
      await loadOverview();
    } catch (error) {
      alert(error.response?.data?.detail || "Unable to process request.");
    }
  };

  if (loading) {
    return (
      <div className="page-wrap">
        <div className="panel">
          <p className="muted-text">Loading admin command center...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="page-wrap">
      <div className="panel">
        <div className="panel-header">
          <div>
            <h1 className="section-title">Admin Command Center</h1>
            <p className="muted-text">Monitor customers, packages, requests, and live recharge operations.</p>
          </div>
          <div className="mini-badge">{pendingRequests.length} pending approvals</div>
        </div>

        <div className="stats-grid">
          <div className="metric-card"><span>Total users</span><strong>{overview.metrics?.total_users || 0}</strong></div>
          <div className="metric-card"><span>Customers</span><strong>{overview.metrics?.customers || 0}</strong></div>
          <div className="metric-card"><span>Active SIMs</span><strong>{overview.metrics?.active_sims || 0}</strong></div>
          <div className="metric-card"><span>Live plans</span><strong>{overview.metrics?.plans_live || 0}</strong></div>
          <div className="metric-card"><span>Pending requests</span><strong>{overview.metrics?.pending_requests || 0}</strong></div>
          <div className="metric-card"><span>Recharge events</span><strong>{overview.metrics?.today_recharges || 0}</strong></div>
        </div>

        <div className="section-block">
          <h2 className="section-subtitle">Pending Recharge Requests</h2>
          <div className="stack-list">
            {pendingRequests.map((request) => (
              <article key={request._id} className="list-card">
                <div className="card-topline">
                  <strong>{request.customer_name || request.user_id}</strong>
                  <span className="status-pill status-pending">{request.status}</span>
                </div>
                <p className="muted-text">
                  {request.sim_mobile_number || request.sim_id} requesting {request.plan_name || request.plan_id}
                </p>
                <p className="muted-text">Amount: {formatCurrency(request.amount)} • {formatDate(request.requested_at)}</p>
                {request.customer_note && <p className="muted-text">Customer note: {request.customer_note}</p>}
                <div className="action-row">
                  <button className="button-primary" onClick={() => handleDecision(request._id, "approve")}>
                    Approve & recharge
                  </button>
                  <button className="button-secondary" onClick={() => handleDecision(request._id, "reject")}>
                    Reject
                  </button>
                </div>
              </article>
            ))}
            {!pendingRequests.length && <p className="muted-text">No pending approvals right now.</p>}
          </div>
        </div>

        <div className="section-block">
          <h2 className="section-subtitle">Customer Recharge Actions</h2>
          <div className="cards-grid">
            {customerUsers.map((customer) => {
              const customerSims = (overview.sims || []).filter((sim) => sim.user_id === customer._id);
              return (
                <article key={customer._id} className="card">
                  <h3>{customer.name}</h3>
                  <p className="muted-text">{customer.email}</p>
                  <div className="stack-list compact-stack">
                    {customerSims.map((sim) => (
                      <div key={sim._id} className="list-card inner-card">
                        <div className="card-topline">
                          <strong>{sim.mobile_number}</strong>
                          <span className="status-pill status-approved">{sim.status}</span>
                        </div>
                        <select
                          value={planSelection[sim._id] || ""}
                          onChange={(e) =>
                            setPlanSelection((current) => ({ ...current, [sim._id]: e.target.value }))
                          }
                        >
                          <option value="">Choose package</option>
                          {(overview.plans || []).map((plan) => (
                            <option key={plan._id} value={plan._id}>
                              {plan.name} - {formatCurrency(plan.price)}
                            </option>
                          ))}
                        </select>
                        <button className="button-primary" onClick={() => handleDirectRecharge(sim._id)}>
                          Recharge this SIM
                        </button>
                      </div>
                    ))}
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
};

export default AdminDashboard;
