import { Link } from "react-router-dom";
import { useContext } from "react";
import { AuthContext } from "../context/AuthContext";

const Sidebar = () => {
  const { user } = useContext(AuthContext);

  return (
    <div style={styles.sidebar}>
      <Link to="/dashboard">Dashboard</Link>

      {user?.role === "customer" && (
        <>
          <Link to="/sims">My SIMs</Link>
          <Link to="/plans">Plans</Link>
          <Link to="/recharge">Recharge</Link>
          <Link to="/usage">Usage</Link>
        </>
      )}

      {user?.role === "agent" && (
        <Link to="/agent">Activate SIM</Link>
      )}

      {user?.role === "admin" && (
        <>
          <Link to="/admin">Admin Dashboard</Link>
          <Link to="/plans">Manage Plans</Link>
        </>
      )}
    </div>
  );
};

const styles = {
  sidebar: {
    width: "220px",
    background: "#0a0a0a",
    padding: "20px",
    height: "100vh",
    display: "flex",
    flexDirection: "column",
    gap: "15px",
  },
};

export default Sidebar;