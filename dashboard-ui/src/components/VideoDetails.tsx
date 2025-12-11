import React, { useEffect, useState } from "react";
import {
  fetchVideoMetrics,
  fetchFunnel,
  VideoMetrics,
  Funnel
} from "../api/metrics";

type Props = {
  contentId: string;
};

const VideoDetails: React.FC<Props> = ({ contentId }) => {
  const [metrics, setMetrics] = useState<VideoMetrics | null>(null);
  const [funnel, setFunnel] = useState<Funnel | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    if (!contentId) return;
    setLoading(true);
    setError(null);
    try {
      const [m, f] = await Promise.all([
        fetchVideoMetrics(contentId),
        fetchFunnel(contentId)
      ]);
      setMetrics(m);
      setFunnel(f);
    } catch (e: any) {
      setError(e.message || "Failed to load video metrics");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [contentId]);

  if (!contentId) {
    return (
      <div className="card">
        <div className="section-title">Video Details</div>
        <div className="section-subtitle">
          Enter or select a content ID to view metrics.
        </div>
      </div>
    );
  }

  return (
    <div className="card">
      <div className="section-title">Video Details</div>
      <div className="section-subtitle">
        Aggregated metrics and engagement funnel for <span className="badge">{contentId}</span>
      </div>

      {loading && <div style={{ marginTop: "0.75rem" }}>Loading…</div>}
      {error && (
        <div style={{ marginTop: "0.75rem", color: "#dc2626", fontSize: "0.85rem" }}>
          Error: {error}
        </div>
      )}

      {!loading && !error && metrics && (
        <div style={{ marginTop: "0.75rem" }}>
          <div style={{ display: "flex", gap: "1.5rem", fontSize: "0.9rem" }}>
            <div>
              <div style={{ fontSize: "0.75rem", color: "#6b7280" }}>Views</div>
              <div style={{ fontWeight: 600 }}>{metrics.views}</div>
            </div>
            <div>
              <div style={{ fontSize: "0.75rem", color: "#6b7280" }}>Unique Viewers</div>
              <div style={{ fontWeight: 600 }}>{metrics.unique_viewers}</div>
            </div>
            <div>
              <div style={{ fontSize: "0.75rem", color: "#6b7280" }}>Likes</div>
              <div style={{ fontWeight: 600 }}>{metrics.likes}</div>
            </div>
          </div>

          {funnel && (
            <div style={{ marginTop: "1.25rem" }}>
              <div className="section-title" style={{ fontSize: "0.95rem" }}>
                Engagement Funnel
              </div>
              <div className="section-subtitle">
                Rough drop-off across key playback milestones.
              </div>

              <div style={{ marginTop: "0.75rem" }}>
                {funnel.steps.map((step) => {
                  const maxCount = Math.max(
                    ...funnel.steps.map((s) => s.count || 0),
                    1
                  );
                  const pct = Math.round((step.count / maxCount) * 100);
                  return (
                    <div
                      key={step.step}
                      style={{ marginBottom: "0.35rem", fontSize: "0.85rem" }}
                    >
                      <div
                        style={{
                          display: "flex",
                          justifyContent: "space-between",
                          marginBottom: "0.15rem"
                        }}
                      >
                        <span>{step.step}</span>
                        <span>
                          {step.count} ({pct}%)
                        </span>
                      </div>
                      <div
                        style={{
                          height: "6px",
                          borderRadius: "999px",
                          backgroundColor: "#e5e7eb",
                          overflow: "hidden"
                        }}
                      >
                        <div
                          style={{
                            width: `${pct}%`,
                            height: "100%",
                            borderRadius: "999px",
                            background:
                              "linear-gradient(90deg, #22c55e, #0ea5e9)"
                          }}
                        />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          )}
        </div>
      )}

      {!loading && !error && !metrics && contentId && (
        <div style={{ marginTop: "0.75rem", fontSize: "0.9rem", color: "#6b7280" }}>
          No metrics found for this content ID yet.
        </div>
      )}
    </div>
  );
};

export default VideoDetails;
