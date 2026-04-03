import { useState } from "react";
import { useNavigate, useSearchParams, Link } from "react-router-dom";
import { registerUser } from "../api/authApi";

export default function Register() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const defaultRole = searchParams.get("role") || "customer";
  const [form, setForm] = useState({ name: "", email: "", password: "", role: defaultRole });

  const handleSubmit = async () => {
    try {
      await registerUser(form);
      alert("Registered successfully. Please log in.");
      navigate(`/login?role=${form.role}`);
    } catch (error) {
      alert(error.response?.data?.detail || "Registration failed. Please try again.");
    }
  };

  return (
    <div className="page-wrap centered-panel">
      <div className="panel form-card">
        <h1 className="section-title">Register</h1>

        <div className="form-field">
          <label htmlFor="register-name">Name</label>
          <input
            id="register-name"
            name="name"
            value={form.name}
            onChange={(e) => setForm({ ...form, name: e.target.value })}
            placeholder="Full name"
          />
        </div>

        <div className="form-field">
          <label htmlFor="register-email">Email</label>
          <input
            id="register-email"
            name="email"
            type="email"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
            placeholder="you@example.com"
          />
        </div>

        <div className="form-field">
          <label htmlFor="register-password">Password</label>
          <input
            id="register-password"
            name="password"
            type="password"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
            placeholder="********"
          />
        </div>

        <div className="form-field">
          <label htmlFor="register-role">Role</label>
          <select
            id="register-role"
            name="role"
            value={form.role}
            onChange={(e) => setForm({ ...form, role: e.target.value })}
          >
            <option value="customer">Customer</option>
            <option value="agent">Agent</option>
            <option value="admin">Admin</option>
          </select>
        </div>

        <button className="button-primary" onClick={handleSubmit}>
          Register now
        </button>

        <p className="muted-text">
          Already registered? <Link to={`/login?role=${form.role}`}>Sign in</Link>
        </p>
      </div>
    </div>
  );
}
