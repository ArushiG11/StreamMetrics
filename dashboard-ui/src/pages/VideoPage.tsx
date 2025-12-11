import React, { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import VideoDetails from "../components/VideoDetails";

const VideoPage: React.FC = () => {
  const { contentId: routeContentId } = useParams();
  const navigate = useNavigate();
  const [inputId, setInputId] = useState(routeContentId ?? "");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputId.trim()) return;
    navigate(`/video/${encodeURIComponent(inputId.trim())}`);
  };

  return (
    <div style={{ display: "grid", gap: "1.25rem" }}>
      <div className="card">
        <div className="section-title">Lookup Video by Content ID</div>
        <div className="section-subtitle">
          Paste a content ID from logs or the Top Videos table to inspect metrics.
        </div>

        <form
          onSubmit={handleSubmit}
          style={{ marginTop: "0.75rem", display: "flex", gap: "0.5rem" }}
        >
          <input
            value={inputId}
            onChange={(e) => setInputId(e.target.value)}
            placeholder="e.g. video-001"
            className="input"
          />
          <button type="submit" className="button">
            View
          </button>
        </form>
      </div>

      <VideoDetails contentId={routeContentId ?? ""} />
    </div>
  );
};

export default VideoPage;
