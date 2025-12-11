import React from "react";
import { Link, useLocation } from "react-router-dom";

const NavBar: React.FC = () => {
  const location = useLocation();

  return (
    <header
      style={{
        background: "#111827",
        color: "#f9fafb",
        padding: "0.75rem 1.5rem",
        boxShadow: "0 10px 25px rgba(15,23,42,0.25)"
      }}
    >
      <div
        style={{
          maxWidth: "1200px",
          margin: "0 auto",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between"
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
          <span
            style={{
              display: "inline-flex",
              width: "28px",
              height: "28px",
              borderRadius: "999px",
              background: "linear-gradient(135deg,#22c55e,#0ea5e9)",
              alignItems: "center",
              justifyContent: "center",
              fontWeight: 700,
              fontSize: "0.9rem"
            }}
          >
            TM
          </span>
          <span style={{ fontWeight: 600 }}>Telemetry Metrics</span>
        </div>

        <nav style={{ display: "flex", gap: "1rem", fontSize: "0.9rem" }}>
          <Link
            to="/dashboard"
            style={{
              color: location.pathname.startsWith("/dashboard") ? "#ffffff" : "#e5e7eb",
              textDecoration: "none",
              fontWeight: location.pathname.startsWith("/dashboard") ? 600 : 400
            }}
          >
            Dashboard
          </Link>
        </nav>
      </div>
    </header>
  );
};

export default NavBar;
