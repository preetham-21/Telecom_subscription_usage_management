import { useState, useContext } from "react";
import { useNavigate, useSearchParams, Link } from "react-router-dom";
import { loginUser } from "../api/authApi";
import { AuthContext } from "../context/AuthContext";

export default function Login() {
  const [form, setForm] = useState({ email: "", password: "" });
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const { login } = useContext(AuthContext);
  const role = searchParams.get("role") || "";

  const handleLogin = async () => {
    try {
      const res = await loginUser(form);
      login(res.data.access_token);
      navigate("/dashboard");
    } catch (error) {
      alert(error.response?.data?.detail || "Login failed. Check your credentials.");
    }
  };

  return (
    <div className="page-wrap centered-panel">
      <div className="panel form-card">
        <h1 className="section-title">Login</h1>
        {role && (
          <p className="muted-text">
            Selected role: <strong>{role}</strong>
          </p>
        )}

        <div className="form-field">
          <label htmlFor="login-email">Email</label>
          <input
            id="login-email"
            name="email"
            type="email"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
            placeholder="you@example.com"
          />
        </div>

        <div className="form-field">
          <label htmlFor="login-password">Password</label>
          <input
            id="login-password"
            name="password"
            type="password"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
            placeholder="********"
          />
        </div>

        <button className="button-primary" onClick={handleLogin}>
          Sign in
        </button>

        <p className="muted-text">
          New here? <Link to={`/register?role=${role || "customer"}`}>Create an account</Link>
        </p>
      </div>
    </div>
  );
}
