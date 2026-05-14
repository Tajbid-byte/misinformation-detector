"use client";

import { useState } from "react";
import { analyzeContent } from "@/lib/api";
import { AnalysisRequest, AnalysisResponse } from "@/types";

export function useAnalysis() {
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function analyze(payload: AnalysisRequest) {
    setLoading(true);
    setError(null);
    setAnalysis(null);
    try {
      const result = await analyzeContent(payload);
      setAnalysis(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  return { analysis, loading, error, analyze };
}
