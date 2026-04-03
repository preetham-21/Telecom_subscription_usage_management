import { Routes, Route } from "react-router-dom";

import Home from "../pages/Home";
import Login from "../pages/Login";
import Register from "../pages/Register";
import Dashboard from "../pages/Dashboard";
import MySIMs from "../pages/MySIMs";
import Plans from "../pages/Plans";
import Recharge from "../pages/Recharge";
import Usage from "../pages/Usage";
import AgentDashboard from "../pages/AgentDashboard";
import AdminDashboard from "../pages/AdminDashboard";
import Unauthorized from "../pages/Unauthorized";

import ProtectedRoute from "../components/ProtectedRoute";

const AppRoutes = () => {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      <Route
        path="/dashboard"
        element={<ProtectedRoute><Dashboard /></ProtectedRoute>}
      />

      <Route
        path="/sims"
        element={
          <ProtectedRoute allowedRoles={["customer", "admin"]}>
            <MySIMs />
          </ProtectedRoute>
        }
      />

      <Route
        path="/plans"
        element={
          <ProtectedRoute allowedRoles={["customer", "agent", "admin"]}>
            <Plans />
          </ProtectedRoute>
        }
      />

      <Route
        path="/recharge"
        element={
          <ProtectedRoute allowedRoles={["customer", "admin"]}>
            <Recharge />
          </ProtectedRoute>
        }
      />

      <Route
        path="/usage"
        element={
          <ProtectedRoute allowedRoles={["customer", "admin"]}>
            <Usage />
          </ProtectedRoute>
        }
      />

      <Route
        path="/agent"
        element={
          <ProtectedRoute allowedRoles={["agent"]}>
            <AgentDashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/admin"
        element={
          <ProtectedRoute allowedRoles={["admin"]}>
            <AdminDashboard />
          </ProtectedRoute>
        }
      />

      <Route path="/unauthorized" element={<Unauthorized />} />
      <Route path="*" element={<Home />} />
    </Routes>
  );
};

export default AppRoutes;
