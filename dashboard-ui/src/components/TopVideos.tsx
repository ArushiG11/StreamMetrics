import React, { useEffect, useState } from "react";
import { fetchTopVideos, TopVideo } from "../api/metrics";
import { Link } from "react-router-dom";

const TopVideos: React.FC = () => {
  const [data, setData] = useState<TopVideo[]>([]);
  const [limit, setLimit] = useState(10);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetchTopVideos(limit);
      setData(res);
    } catch (e: any) {
      setError(e.message || "Failed to load top videos");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [limit]);

  return (
    <div className="card">
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          marginBottom: "0.75rem",
          alignItems: "center"
        }}
      >
        <div>
          <div className="section-title">Top Videos</div>
          <div className="section-subtitle">
            Ranked by total views, with likes as a secondary signal.
          </div>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: "0.5rem" }}>
          <label style={{ fontSize: "0.8rem", color: "#6b7280" }}>Rows</label>
          <select
            value={limit}
            onChange={(e) => setLimit(Number(e.target.value))}
            className="input"
            style={{ width: "4rem", padding: "0.25rem 0.5rem" }}
          >
            <option value={5}>5</option>
            <option value={10}>10</option>
            <option value={25}>25</option>
          </select>
        </div>
      </div>

      {loading && <div style={{ fontSize: "0.85rem" }}>Loading…</div>}
      {error && (
        <div style={{ fontSize: "0.85rem", color: "#dc2626" }}>Error: {error}</div>
      )}

      {!loading && !error && (
        <>
          {data.length === 0 ? (
            <div style={{ fontSize: "0.85rem", color: "#6b7280" }}>
              No data yet. Send some events into the system.
            </div>
          ) : (
            <table className="table">
              <thead>
                <tr>
                  <th>Rank</th>
                  <th>Content ID</th>
                  <th>Views</th>
                  <th>Likes</th>
                  <th>CTR (likes/views)</th>
                </tr>
              </thead>
              <tbody>
                {data.map((row, idx) => {
                  const ctr =
                    row.views > 0 ? `${((row.likes / row.views) * 100).toFixed(1)}%` : "—";
                  return (
                    <tr key={row.content_id}>
                      <td>{idx + 1}</td>
                      <td>
                        <Link
                          to={`/video/${encodeURIComponent(row.content_id)}`}
                          style={{ color: "#2563eb", textDecoration: "none" }}
                        >
                          {row.content_id}
                        </Link>
                      </td>
                      <td>{row.views}</td>
                      <td>{row.likes}</td>
                      <td>{ctr}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          )}
        </>
      )}
    </div>
  );
};

export default TopVideos;
