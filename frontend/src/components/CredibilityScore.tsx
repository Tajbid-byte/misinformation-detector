import { CredibilityScore as Score } from "@/types";
import { Badge } from "@/components/ui/Badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";

export function CredibilityScore({ score }: { score: Score }) {
  return (
    <Card>
      <CardHeader>
        <div className="flex items-center justify-between gap-4">
          <CardTitle>Credibility score</CardTitle>
          <Badge>{score.risk_level} risk</Badge>
        </div>
      </CardHeader>
      <CardContent>
        <div className="flex items-end gap-3">
          <span className="text-6xl font-black tracking-tight text-slate-950">{score.overall_score}</span>
          <span className="pb-2 text-lg font-semibold text-slate-500">/100</span>
        </div>
        <div className="mt-4 h-3 overflow-hidden rounded-full bg-slate-100">
          <div className="h-full rounded-full bg-slate-950" style={{ width: `${score.overall_score}%` }} />
        </div>
        <p className="mt-4 text-lg font-semibold text-slate-800">{score.label} credibility</p>
        <ul className="mt-3 space-y-2 text-sm leading-6 text-slate-600">
          {score.reasons.map((reason) => <li key={reason}>• {reason}</li>)}
        </ul>
      </CardContent>
    </Card>
  );
}
