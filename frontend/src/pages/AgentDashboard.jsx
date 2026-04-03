import { useState } from "react";
import { activateSIM } from "../api/simApi";

const AgentDashboard = () => {
  const [form, setForm] = useState({ mobile_number: "", user_id: "" });

  const handleActivate = async () => {
    try {
      await activateSIM(form);
      alert("SIM activated successfully.");
      setForm({ mobile_number: "", user_id: "" });
    } catch (error) {
      alert(error.response?.data?.detail || "Activation failed.");
    }
  };

  return (
    <div className="page-wrap centered-panel">
      <div className="panel form-card">
        <h1 className="section-title">Agent Dashboard</h1>
        <p className="muted-text">Activate a new SIM for a customer quickly and securely.</p>

        <div className="form-field">
          <label htmlFor="sim-mobile-number">Mobile Number</label>
          <input
            id="sim-mobile-number"
            name="mobile_number"
            placeholder="9876543210"
            value={form.mobile_number}
            onChange={(e) => setForm({ ...form, mobile_number: e.target.value })}
          />
        </div>

        <div className="form-field">
          <label htmlFor="customer-user-id">Customer User ID</label>
          <input
            id="customer-user-id"
            name="user_id"
            placeholder="Customer User ID"
            value={form.user_id}
            onChange={(e) => setForm({ ...form, user_id: e.target.value })}
          />
        </div>

        <button className="button-primary" onClick={handleActivate}>
          Activate SIM
        </button>
      </div>
    </div>
  );
};

export default AgentDashboard;
