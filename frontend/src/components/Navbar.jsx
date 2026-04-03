import { Link } from "react-router-dom";
import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";

const Navbar = () => {
  const { logout, user } = useContext(AuthContext);
  const role = user?.role;

  return (
    <header className="navbar">
      <div className="brand-group">
        <Link to="/dashboard" className="brand">
          Telecom Manager
        </Link>
        <span className="brand-subtitle">Operations-grade workspace</span>
      </div>

      <nav className="nav-menu">
        <Link to="/dashboard" className="nav-link">
          Dashboard
        </Link>
        <Link to="/plans" className="nav-link">
          Packages
        </Link>
        {role === "customer" && (
          <>
            <Link to="/sims" className="nav-link">
              My SIMs
            </Link>
            <Link to="/recharge" className="nav-link">
              Recharge
            </Link>
            <Link to="/usage" className="nav-link">
              Usage
            </Link>
          </>
        )}
        {role === "agent" && (
          <Link to="/agent" className="nav-link">
            Activate SIM
          </Link>
        )}
        {role === "admin" && (
          <>
            <Link to="/admin" className="nav-link">
              Admin
            </Link>
            <Link to="/recharge" className="nav-link">
              Requests
            </Link>
            <Link to="/usage" className="nav-link">
              Usage
            </Link>
          </>
        )}
      </nav>

      <div className="nav-actions">
        <span className="nav-role capitalize">{role}</span>
        <button className="button-secondary" onClick={logout}>
          Logout
        </button>
      </div>
    </header>
  );
};

export default Navbar;
