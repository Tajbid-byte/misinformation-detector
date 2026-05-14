"use client";

import { useEffect, useState } from "react";

const WS_URL = process.env.NEXT_PUBLIC_WS_URL || "ws://localhost:8000";

type ProgressEvent = {
  analysis_id: string;
  stage: string;
  message: string;
  progress: number;
  timestamp: string;
};

export function useWebSocket(analysisId?: string) {
  const [events, setEvents] = useState<ProgressEvent[]>([]);

  useEffect(() => {
    if (!analysisId) return;
    const socket = new WebSocket(`${WS_URL}/api/v1/ws/${analysisId}`);
    socket.onmessage = (message) => {
      try {
        const event = JSON.parse(message.data) as ProgressEvent;
        setEvents((prev) => [...prev, event]);
      } catch {
        // Ignore malformed events.
      }
    };
    return () => socket.close();
  }, [analysisId]);

  return events;
}
