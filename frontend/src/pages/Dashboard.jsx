import { Link } from "react-router-dom";

const roleCopy = {
  customer: "Track your SIMs, monitor usage, and raise recharge requests in one place.",
  agent: "Activate new SIMs quickly and keep customer onboarding moving smoothly.",
  admin: "Oversee users, recharge requests, plans, and revenue operations from one dashboard.",
};

const Dashboard = () => {
  const role = localStorage.getItem("role");

  return (
    <div className="page-wrap">
      <div className="panel">
        <div className="panel-header">
          <div>
            <h1 className="section-title">Operations Dashboard</h1>
            <p className="muted-text">
              You are logged in as a <strong className="capitalize">{role}</strong>.
            </p>
          </div>
          <div className="mini-badge">Live workspace</div>
        </div>

        <div className="insight-banner">
          <h3>What you can do now</h3>
          <p>{roleCopy[role] || "Choose a workspace below to continue."}</p>
        </div>

        <div className="cards-grid">
          {(role === "customer" || role === "admin") && (
            <Link to="/sims" className="card highlight-card">
              <h3>My SIMs</h3>
              <p>View active numbers, network circles, and recharge readiness.</p>
            </Link>
          )}

          <Link to="/plans" className="card">
            <h3>Mobile Packages</h3>
            <p>Browse curated packages with pricing, benefits, and recharge suitability.</p>
          </Link>

          {role === "customer" && (
            <>
              <Link to="/recharge" className="card highlight-card">
                <h3>Request Recharge</h3>
                <p>Choose a SIM, request a pack, and follow approval status instantly.</p>
              </Link>
              <Link to="/usage" className="card">
                <h3>Usage Analytics</h3>
                <p>Review recent data, calling, and SMS usage across your numbers.</p>
              </Link>
            </>
          )}

          {role === "agent" && (
            <Link to="/agent" className="card highlight-card">
              <h3>Activate SIM</h3>
              <p>Create and activate new SIM cards for new customers.</p>
            </Link>
          )}

          {role === "admin" && (
            <>
              <Link to="/admin" className="card highlight-card">
                <h3>Admin Command Center</h3>
                <p>Approve recharge requests, recharge customers directly, and monitor activity.</p>
              </Link>
              <Link to="/recharge" className="card">
                <h3>Recharge Queue</h3>
                <p>Review request statuses and coordinate package fulfilment across users.</p>
              </Link>
              <Link to="/usage" className="card">
                <h3>Usage Oversight</h3>
                <p>Inspect customer consumption and identify high-usage accounts quickly.</p>
              </Link>
            </>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
