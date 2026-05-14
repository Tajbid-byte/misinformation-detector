"use client";

import { useEffect, useState } from "react";
import { getSources } from "@/lib/api";
import { TrustedSource } from "@/types";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";

export default function SourcesPage() {
  const [sources, setSources] = useState<TrustedSource[]>([]);

  useEffect(() => {
    getSources().then(setSources).catch(() => setSources([]));
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-slate-950">Trusted sources</h1>
        <p className="mt-2 text-slate-600">Starter source registry used for reliability scoring. Extend this list for your target country, language, and domain.</p>
      </div>
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {sources.map((source) => (
          <Card key={source.domain}>
            <CardHeader>
              <div className="flex items-start justify-between gap-3">
                <CardTitle>{source.name}</CardTitle>
                <Badge>{source.reliability_score}/100</Badge>
              </div>
            </CardHeader>
            <CardContent>
              <p className="font-mono text-sm text-slate-500">{source.domain}</p>
              <p className="mt-2 text-sm font-medium text-slate-700">{source.category}</p>
              <p className="mt-3 text-sm leading-6 text-slate-600">{source.notes}</p>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}
