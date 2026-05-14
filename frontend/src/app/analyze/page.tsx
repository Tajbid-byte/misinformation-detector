"use client";

import { AnalysisForm } from "@/components/AnalysisForm";
import { ResultsDashboard } from "@/components/ResultsDashboard";
import { Card, CardContent } from "@/components/ui/Card";
import { LoadingSpinner } from "@/components/ui/LoadingSpinner";
import { useAnalysis } from "@/hooks/useAnalysis";

export default function AnalyzePage() {
  const { analysis, loading, error, analyze } = useAnalysis();

  return (
    <div className="grid gap-6 lg:grid-cols-[0.9fr_1.1fr]">
      <section className="space-y-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-slate-950">Analyze content</h1>
          <p className="mt-2 text-slate-600">Paste a suspicious post, article, or claim. Add the source URL when available.</p>
        </div>
        <AnalysisForm onSubmit={analyze} loading={loading} />
      </section>

      <section>
        {loading && (
          <Card>
            <CardContent className="flex min-h-80 flex-col items-center justify-center gap-4 text-center">
              <LoadingSpinner />
              <div>
                <h2 className="text-xl font-semibold">Running analysis</h2>
                <p className="mt-2 text-slate-600">Extracting claims, checking source signals, and calculating spread risk.</p>
              </div>
            </CardContent>
          </Card>
        )}

        {error && (
          <Card>
            <CardContent className="text-red-600">{error}</CardContent>
          </Card>
        )}

        {!loading && analysis && <ResultsDashboard analysis={analysis} />}

        {!loading && !analysis && !error && (
          <Card>
            <CardContent className="min-h-80 text-slate-600">
              Your analysis result will appear here. Tiny newsroom command center vibes, minus the coffee stains.
            </CardContent>
          </Card>
        )}
      </section>
    </div>
  );
}
