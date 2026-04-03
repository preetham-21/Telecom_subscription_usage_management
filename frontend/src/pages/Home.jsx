import { useState } from "react";
import { useNavigate } from "react-router-dom";

const demoUsers = [
  { role: "customer", email: "priya@example.com", password: "customer123" },
  { role: "agent", email: "agent@telecom.local", password: "agent123" },
  { role: "admin", email: "admin@telecom.local", password: "admin123" },
];

const Home = () => {
  const [role, setRole] = useState("customer");
  const navigate = useNavigate();

  return (
    <div className="hero-panel">
      <div className="hero-copy">
        <p className="eyebrow">Welcome</p>
        <h1>Telecom operations, recharge workflows, and usage insight in one workspace</h1>
        <p className="hero-text">
          Explore a more production-style setup with seeded demo data, customer recharge requests,
          admin approvals, direct package fulfilment, and richer operational dashboards.
        </p>

        <div className="form-card">
          <label className="form-field">
            Role
            <select value={role} onChange={(e) => setRole(e.target.value)}>
              <option value="customer">Customer</option>
              <option value="agent">Agent</option>
              <option value="admin">Admin</option>
            </select>
          </label>

          <div className="hero-actions">
            <button className="button-primary" onClick={() => navigate(`/login?role=${role}`)}>
              Login as {role}
            </button>
            <button className="button-secondary" onClick={() => navigate(`/register?role=${role}`)}>
              Register as {role}
            </button>
          </div>
        </div>

        <div className="demo-credentials">
          <h3>Demo credentials</h3>
          <div className="cards-grid compact-grid">
            {demoUsers.map((user) => (
              <div key={user.role} className="card">
                <h4 className="capitalize">{user.role}</h4>
                <p className="muted-text">{user.email}</p>
                <p className="muted-text">{user.password}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Home;
