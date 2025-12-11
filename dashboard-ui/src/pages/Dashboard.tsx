import React from "react";
import TopVideos from "../components/TopVideos";
import { Link } from "react-router-dom";

const Dashboard: React.FC = () => {
  return (
    <div style={{ display: "grid", gap: "1.25rem" }}>
      <TopVideos />

      <div className="card">
        <div className="section-title">How to read this dashboard</div>
        <div
          className="section-subtitle"
          style={{ marginTop: "0.3rem", maxWidth: "700px", lineHeight: 1.5 }}
        >
          This UI sits on top of your telemetry pipeline:
          <br />
          <span style={{ fontFamily: "monospace", fontSize: "0.85rem" }}>
            client events → ingestion-service → Pub/Sub → aggregator-service → Postgres
            → analytics-api → dashboard
          </span>
          <br />
          <br />
          As you send more{" "}
          <span className="badge" style={{ marginRight: "0.25rem" }}>
            PLAY
          </span>
          and
          <span className="badge" style={{ marginLeft: "0.25rem" }}>
            LIKE
          </span>{" "}
          events into the system, this dashboard will reflect those aggregates in
          near real-time.
        </div>

        <div style={{ marginTop: "0.75rem" }}>
          <Link
            to="/video/video-001"
            style={{
              fontSize: "0.85rem",
              color: "#2563eb",
              textDecoration: "none",
              fontWeight: 500
            }}
          >
            Jump to a sample Video Details view →
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
