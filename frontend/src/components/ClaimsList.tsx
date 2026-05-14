import { ClaimCheck } from "@/types";
import { Badge } from "@/components/ui/Badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";

export function ClaimsList({ claims }: { claims: ClaimCheck[] }) {
  return (
    <Card>
      <CardHeader><CardTitle>Extracted claims</CardTitle></CardHeader>
      <CardContent className="space-y-4">
        {claims.map((claim, index) => (
          <article key={`${claim.claim}-${index}`} className="rounded-2xl border border-slate-200 bg-white/70 p-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <Badge>{claim.verdict}</Badge>
              <span className="text-sm font-medium text-slate-500">Confidence {(claim.confidence * 100).toFixed(0)}%</span>
            </div>
            <p className="mt-3 font-medium text-slate-900">{claim.claim}</p>
            <p className="mt-2 text-sm leading-6 text-slate-600">{claim.explanation}</p>
            {!!claim.suggested_verification_sources.length && (
              <p className="mt-3 text-xs text-slate-500">Check: {claim.suggested_verification_sources.join(", ")}</p>
            )}
          </article>
        ))}
      </CardContent>
    </Card>
  );
}
