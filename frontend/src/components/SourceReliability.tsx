import { SourceReliability as Source } from "@/types";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";

export function SourceReliability({ source }: { source: Source }) {
  return (
    <Card>
      <CardHeader><CardTitle>Source reliability</CardTitle></CardHeader>
      <CardContent>
        <div className="flex items-center justify-between gap-4">
          <div>
            <p className="text-xl font-bold text-slate-950">{source.source_name}</p>
            <p className="font-mono text-sm text-slate-500">{source.domain ?? "No domain"}</p>
          </div>
          <div className="text-right">
            <p className="text-3xl font-black text-slate-950">{source.reliability_score}</p>
            <p className="text-xs text-slate-500">/100</p>
          </div>
        </div>
        <p className="mt-4 text-sm font-semibold text-slate-700">{source.bias_or_context}</p>
        <p className="mt-2 text-sm leading-6 text-slate-600">{source.notes}</p>
      </CardContent>
    </Card>
  );
}
