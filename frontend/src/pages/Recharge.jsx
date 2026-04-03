import { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { getPlans } from "../api/planApi";
import { getRechargeRequests, requestRecharge } from "../api/rechargeApi";
import { getMySIMs } from "../api/simApi";
import { formatCurrency } from "../utils/fromatCurrency";
import { formatDate } from "../utils/formatDate";

const Recharge = () => {
  const role = localStorage.getItem("role");
  const [searchParams] = useSearchParams();
  const [plans, setPlans] = useState([]);
  const [sims, setSims] = useState([]);
  const [requests, setRequests] = useState([]);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [form, setForm] = useState({
    sim_id: searchParams.get("simId") || "",
    plan_id: searchParams.get("planId") || "",
    customer_note: "",
  });

  const loadPage = async () => {
    try {
      const [plansResponse, requestsResponse, simsResponse] = await Promise.all([
        getPlans(),
        getRechargeRequests(),
        getMySIMs(),
      ]);
      setPlans(plansResponse.data || []);
      setRequests(requestsResponse.data || []);
      setSims(simsResponse.data || []);
    } catch (error) {
      console.error(error);
      setPlans([]);
      setRequests([]);
      setSims([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadPage();
  }, []);

  const selectedPlan = useMemo(
    () => plans.find((plan) => plan._id === form.plan_id),
    [plans, form.plan_id]
  );

  const handleRequest = async () => {
    try {
      setSubmitting(true);
      await requestRecharge(form);
      setForm((current) => ({ ...current, customer_note: "" }));
      await loadPage();
      alert("Recharge request submitted.");
    } catch (error) {
      alert(error.response?.data?.detail || "Unable to submit recharge request.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="page-wrap">
      <div className="two-column-layout">
        <section className="panel form-card">
          <h1 className="section-title">{role === "admin" ? "Recharge Queue" : "Request Recharge"}</h1>
          <p className="muted-text">
            {role === "admin"
              ? "Admins can review requests from this screen and use the command center for direct recharges."
              : "Choose a SIM, pick a package, and send a recharge request for approval."}
          </p>

          {loading ? (
            <p className="muted-text">Loading recharge workspace...</p>
          ) : (
            <>
              <div className="form-field">
                <label htmlFor="request-sim-id">SIM</label>
                <select
                  id="request-sim-id"
                  value={form.sim_id}
                  onChange={(e) => setForm({ ...form, sim_id: e.target.value })}
                >
                  <option value="">Choose a SIM</option>
                  {sims.map((sim) => (
                    <option key={sim._id} value={sim._id}>
                      {sim.mobile_number} {sim.nickname ? `- ${sim.nickname}` : ""}
                    </option>
                  ))}
                </select>
              </div>

              <div className="form-field">
                <label htmlFor="request-plan-id">Package</label>
                <select
                  id="request-plan-id"
                  value={form.plan_id}
                  onChange={(e) => setForm({ ...form, plan_id: e.target.value })}
                >
                  <option value="">Choose a package</option>
                  {plans.map((plan) => (
                    <option key={plan._id} value={plan._id}>
                      {plan.name} - {formatCurrency(plan.price)}
                    </option>
                  ))}
                </select>
              </div>

              {selectedPlan && (
                <div className="info-box">
                  <strong>{selectedPlan.name}</strong>
                  <p>{selectedPlan.description}</p>
                  <div className="detail-list">
                    <span>{selectedPlan.validity_days} days</span>
                    <span>{selectedPlan.data_limit}</span>
                    <span>{selectedPlan.calls}</span>
                  </div>
                </div>
              )}

              <textarea
                className="app-textarea"
                placeholder="Add an optional note for the admin team"
                value={form.customer_note}
                onChange={(e) => setForm({ ...form, customer_note: e.target.value })}
              />

              {role === "customer" ? (
                <button className="button-primary" onClick={handleRequest} disabled={submitting}>
                  {submitting ? "Submitting..." : "Request recharge"}
                </button>
              ) : (
                <p className="muted-text">Use the Admin Command Center to recharge a user directly.</p>
              )}
            </>
          )}
        </section>

        <section className="panel">
          <div className="panel-header">
            <div>
              <h2 className="section-subtitle">Request History</h2>
              <p className="muted-text">Recent recharge requests and approval outcomes.</p>
            </div>
            <div className="mini-badge">{requests.length} items</div>
          </div>

          <div className="stack-list">
            {requests.map((request) => (
              <article key={request._id} className="list-card">
                <div className="card-topline">
                  <strong>{request.plan_name || request.plan_id}</strong>
                  <span className={`status-pill status-${request.status}`}>{request.status}</span>
                </div>
                <p className="muted-text">
                  SIM: {request.sim_mobile_number || request.sim_id} • Amount: {formatCurrency(request.amount)}
                </p>
                <p className="muted-text">Requested on {formatDate(request.requested_at)}</p>
                {request.customer_note && <p className="muted-text">Note: {request.customer_note}</p>}
                {request.admin_note && <p className="muted-text">Admin note: {request.admin_note}</p>}
              </article>
            ))}
            {!requests.length && <p className="muted-text">No requests yet. Your next request will appear here.</p>}
          </div>
        </section>
      </div>
    </div>
  );
};

export default Recharge;
