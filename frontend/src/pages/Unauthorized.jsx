import { Link, useLocation } from "react-router-dom";

const Unauthorized = () => {
  const location = useLocation();
  const message = location.state?.message || "You do not have access to this operation.";

  return (
    <div className="page-wrap centered-panel">
      <div className="panel">
        <h1 className="section-title">Access Denied</h1>
        <p className="muted-text">{message}</p>
        <Link to="/" className="button-primary">
          Return to Home
        </Link>
      </div>
    </div>
  );
};

export default Unauthorized;
