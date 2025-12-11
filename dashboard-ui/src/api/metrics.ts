export type VideoMetrics = {
  content_id: string;
  views: number;
  unique_viewers: number;
  likes: number;
};

export type TopVideo = {
  content_id: string;
  views: number;
  likes: number;
};

export type UserMetrics = {
  user_id: string;
  sessions: number;
  videos_watched: number;
};

export type RegionMetrics = {
  region: string;
  views: number;
};

export type FunnelStep = {
  step: string;
  count: number;
};

export type Funnel = {
  content_id: string;
  steps: FunnelStep[];
};

const API_BASE = "/api";

async function getJson<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`Request failed (${res.status})`);
  }
  return res.json();
}

export function fetchTopVideos(limit = 20): Promise<TopVideo[]> {
  return getJson<TopVideo[]>(`${API_BASE}/metrics/top-videos?limit=${limit}`);
}

export function fetchVideoMetrics(contentId: string): Promise<VideoMetrics> {
  return getJson<VideoMetrics>(`${API_BASE}/metrics/video/${encodeURIComponent(contentId)}`);
}

export function fetchRegionMetrics(): Promise<RegionMetrics[]> {
  return getJson<RegionMetrics[]>(`${API_BASE}/metrics/regions`);
}

export function fetchFunnel(contentId: string): Promise<Funnel> {
  return getJson<Funnel>(`${API_BASE}/metrics/funnel/${encodeURIComponent(contentId)}`);
}
