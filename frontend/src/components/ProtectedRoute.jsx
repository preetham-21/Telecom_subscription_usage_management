import { Navigate } from "react-router-dom";
import { jwtDecode } from "jwt-decode";

const ProtectedRoute = ({ children, allowedRoles }) => {
  const token = localStorage.getItem("token");
  let userRole = localStorage.getItem("role");

  if (!token) return <Navigate to="/login" replace />;

  if (!userRole) {
    try {
      const decoded = jwtDecode(token);
      userRole = decoded?.role;
      if (userRole) {
        localStorage.setItem("role", userRole);
      }
    } catch {
      return <Navigate to="/login" replace />;
    }
  }

  if (allowedRoles && !allowedRoles.includes(userRole)) {
    return (
      <Navigate
        to="/unauthorized"
        replace
        state={{ message: "You do not have access to this operation." }}
      />
    );
  }

  return children;
};

export default ProtectedRoute;
