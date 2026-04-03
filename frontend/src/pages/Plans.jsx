import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { createPlan, getPlans } from "../api/planApi";
import useFetch from "../hooks/useFetch";
import { formatCurrency } from "../utils/fromatCurrency";

const demoPlans = [
  {
    _id: "demo-plan-a",
    name: "Unlimited Max 5G",
    price: 699,
    validity_days: 28,
    data_limit: "3GB/day",
    calls: "Unlimited",
    description: "Premium everyday package for streamers, remote workers, and families.",
    category: "Premium",
    speed: "Priority 5G",
    sms_benefits: "100 SMS/day",
    popular: true,
  },
  {
    _id: "demo-plan-b",
    name: "Value Smart 4G",
    price: 299,
    validity_days: 28,
    data_limit: "1.5GB/day",
    calls: "Unlimited",
    description: "Balanced value plan with good daily data for work, socials, and maps.",
    category: "Value",
    speed: "4G/5G ready",
    sms_benefits: "100 SMS/day",
    popular: true,
  },
  {
    _id: "demo-plan-c",
    name: "Lite Talktime Pack",
    price: 149,
    validity_days: 21,
    data_limit: "6GB total",
    calls: "Unlimited",
    description: "Affordable top-up focused on calls and light browsing.",
    category: "Saver",
    speed: "4G",
    sms_benefits: "300 SMS total",
    popular: false,
  },
  {
    _id: "demo-plan-d",
    name: "Weekend Stream Pack",
    price: 399,
    validity_days: 14,
    data_limit: "2GB/day + OTT bundle",
    calls: "Unlimited",
    description: "Entertainment-friendly short-term plan with streaming-heavy usage in mind.",
    category: "Entertainment",
    speed: "5G",
    sms_benefits: "100 SMS/day",
    popular: false,
  },
  {
    _id: "demo-plan-e",
    name: "Business Pro Connect",
    price: 899,
    validity_days: 30,
    data_limit: "4GB/day",
    calls: "Unlimited + ISD bundle",
    description: "High-priority plan for field teams, executives, and nonstop business communication.",
    category: "Business",
    speed: "Priority 5G",
    sms_benefits: "250 SMS/day",
    popular: true,
  },
  {
    _id: "demo-plan-f",
    name: "Student Flex Pack",
    price: 219,
    validity_days: 24,
    data_limit: "1GB/day + night booster",
    calls: "Unlimited",
    description: "Affordable study-and-social package for students and younger users.",
    category: "Youth",
    speed: "4G/5G ready",
    sms_benefits: "100 SMS/day",
    popular: false,
  },
];

const defaultPlan = {
  name: "",
  price: "",
  validity_days: "",
  data_limit: "",
  calls: "",
  description: "",
  category: "Popular",
  speed: "",
  sms_benefits: "",
  popular: false,
};

const Plans = () => {
  const role = localStorage.getItem("role");
  const { data: apiPlans, loading, refetch } = useFetch(getPlans);
  const plans = apiPlans.length ? apiPlans : demoPlans;
  const usingDemo = !apiPlans.length;
  const [form, setForm] = useState(defaultPlan);
  const [saving, setSaving] = useState(false);

  const featuredPlans = useMemo(
    () => [...plans].sort((a, b) => Number(b.popular) - Number(a.popular)),
    [plans]
  );

  const handleCreatePlan = async () => {
    try {
      setSaving(true);
      await createPlan({
        ...form,
        price: Number(form.price),
        validity_days: Number(form.validity_days),
      });
      setForm(defaultPlan);
      await refetch();
      alert("Package added successfully.");
    } catch (error) {
      alert(error.response?.data?.detail || "Unable to create package.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="page-wrap">
      <div className="panel">
        <div className="panel-header">
          <div>
            <h1 className="section-title">Mobile Packages</h1>
            <p className="muted-text">
              Explore ready-to-sell plans with everyday, premium, entertainment, and business mixes.
              {usingDemo && " Demo packages are being shown for a broader catalog preview."}
            </p>
          </div>
          <div className="mini-badge">{plans.length} live plans</div>
        </div>

        {role === "admin" && (
          <div className="compact-form">
            <h3>Create a new package</h3>
            <div className="form-grid">
              <input placeholder="Plan name" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />
              <input placeholder="Price" value={form.price} onChange={(e) => setForm({ ...form, price: e.target.value })} />
              <input placeholder="Validity days" value={form.validity_days} onChange={(e) => setForm({ ...form, validity_days: e.target.value })} />
              <input placeholder="Data limit" value={form.data_limit} onChange={(e) => setForm({ ...form, data_limit: e.target.value })} />
              <input placeholder="Calls" value={form.calls} onChange={(e) => setForm({ ...form, calls: e.target.value })} />
              <input placeholder="Speed" value={form.speed} onChange={(e) => setForm({ ...form, speed: e.target.value })} />
              <input placeholder="SMS benefits" value={form.sms_benefits} onChange={(e) => setForm({ ...form, sms_benefits: e.target.value })} />
              <input placeholder="Category" value={form.category} onChange={(e) => setForm({ ...form, category: e.target.value })} />
            </div>
            <textarea
              className="app-textarea"
              placeholder="Description"
              value={form.description}
              onChange={(e) => setForm({ ...form, description: e.target.value })}
            />
            <label className="inline-check">
              <input
                type="checkbox"
                checked={form.popular}
                onChange={(e) => setForm({ ...form, popular: e.target.checked })}
              />
              Mark as featured package
            </label>
            <button className="button-primary" onClick={handleCreatePlan} disabled={saving}>
              {saving ? "Saving..." : "Create package"}
            </button>
          </div>
        )}

        {loading && apiPlans.length ? (
          <p className="muted-text">Loading package catalog...</p>
        ) : (
          <div className="cards-grid">
            {featuredPlans.map((plan) => (
              <article key={plan._id} className="card package-card">
                <div className="card-topline">
                  <span className="mini-badge">{plan.category || "Featured"}</span>
                  {plan.popular && <span className="status-pill status-approved">Popular</span>}
                </div>
                <h3>{plan.name}</h3>
                <p className="plan-price">{formatCurrency(plan.price)}</p>
                <p className="muted-text">
                  {plan.description || "Built for dependable daily usage and customer retention."}
                </p>

                <div className="detail-list">
                  <span>{plan.validity_days} days</span>
                  <span>{plan.data_limit}</span>
                  <span>{plan.calls}</span>
                  {plan.speed && <span>{plan.speed}</span>}
                  {plan.sms_benefits && <span>{plan.sms_benefits}</span>}
                </div>

                {role === "customer" && (
                  <Link to={`/recharge?planId=${plan._id}`} className="button-secondary inline-link-button">
                    Request this package
                  </Link>
                )}
              </article>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Plans;
