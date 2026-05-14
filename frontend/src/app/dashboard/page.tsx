"use client";

import { useEffect, useState } from "react";
import { getDashboardStats } from "@/lib/api";
import { DashboardStats } from "@/types";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";

export default function DashboardPage() {
  const [stats, setStats] = useState<DashboardStats | null>(null);

  useEffect(() => {
    getDashboardStats().then(setStats).catch(() => setStats(null));
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-slate-950">Dashboard</h1>
        <p className="mt-2 text-slate-600">Live overview of analyzed content during the current backend session.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <Metric title="Total analyses" value={stats?.total_analyses ?? 0} />
        <Metric title="High-risk items" value={stats?.high_risk_items ?? 0} />
        <Metric title="Average score" value={stats?.average_credibility_score ?? 0} />
      </div>

      <Card>
        <CardHeader><CardTitle>Recent analyses</CardTitle></CardHeader>
        <CardContent className="space-y-3">
          {stats?.recent_items?.length ? stats.recent_items.map((item) => (
            <div key={item.analysis_id} className="rounded-2xl border border-slate-200 bg-white/70 p-4">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <p className="font-semibold text-slate-900">{item.summary.slice(0, 120)}...</p>
                <Badge>{item.credibility.label} / {item.credibility.overall_score}</Badge>
              </div>
              <p className="mt-2 text-sm text-slate-500">Risk: {item.credibility.risk_level}</p>
            </div>
          )) : <p className="text-slate-600">No analyses yet. Run one from the Analyze page.</p>}
        </CardContent>
      </Card>
    </div>
  );
}

function Metric({ title, value }: { title: string; value: string | number }) {
  return (
    <Card>
      <CardContent>
        <p className="text-sm text-slate-500">{title}</p>
        <p className="mt-2 text-3xl font-bold text-slate-950">{value}</p>
      </CardContent>
    </Card>
  );
}
