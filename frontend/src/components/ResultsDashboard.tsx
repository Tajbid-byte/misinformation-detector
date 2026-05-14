import { AnalysisResponse } from "@/types";
import { ClaimsList } from "@/components/ClaimsList";
import { CredibilityScore } from "@/components/CredibilityScore";
import { SourceReliability } from "@/components/SourceReliability";
import { SpreadPattern } from "@/components/SpreadPattern";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";

export function ResultsDashboard({ analysis }: { analysis: AnalysisResponse }) {
  return (
    <div className="space-y-4">
      <Card>
        <CardHeader><CardTitle>Analysis summary</CardTitle></CardHeader>
        <CardContent>
          <p className="leading-7 text-slate-700">{analysis.summary}</p>
          <div className="mt-4 rounded-2xl bg-slate-50 p-4">
            <p className="text-sm font-semibold text-slate-700">Recommended next steps</p>
            <ul className="mt-2 space-y-2 text-sm leading-6 text-slate-600">
              {analysis.recommendations.map((item) => <li key={item}>• {item}</li>)}
            </ul>
          </div>
        </CardContent>
      </Card>
      <CredibilityScore score={analysis.credibility} />
      <SourceReliability source={analysis.source_reliability} />
      <ClaimsList claims={analysis.claims} />
      <SpreadPattern spread={analysis.spread_pattern} />
    </div>
  );
}
