import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import NavBar from "./components/NavBar";
import Dashboard from "./pages/Dashboard";
import VideoPage from "./pages/VideoPage";

const App: React.FC = () => {
  return (
    <div className="app">
      <NavBar />
      <main className="app-main">
        <Routes>
          <Route path="/" element={<Navigate to="/dashboard" replace />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/video/:contentId" element={<VideoPage />} />
        </Routes>
      </main>
    </div>
  );
};

export default App;
