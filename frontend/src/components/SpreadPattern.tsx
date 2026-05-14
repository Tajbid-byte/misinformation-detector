import { SpreadPattern as Spread } from "@/types";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";

export function SpreadPattern({ spread }: { spread: Spread }) {
  return (
    <Card>
      <CardHeader><CardTitle>Spread pattern</CardTitle></CardHeader>
      <CardContent>
        <p className="text-sm leading-6 text-slate-600">{spread.summary}</p>
        <div className="mt-4 rounded-2xl bg-slate-50 p-4">
          <div className="mb-4 flex items-center justify-between">
            <span className="text-sm font-medium text-slate-700">Virality score</span>
            <span className="text-xl font-black text-slate-950">{spread.virality_score}/100</span>
          </div>
          <div className="grid gap-3 sm:grid-cols-2">
            {spread.nodes.map((node) => (
              <div key={node.id} className="rounded-2xl border border-slate-200 bg-white p-4">
                <p className="font-semibold text-slate-900">{node.label}</p>
                <p className="text-sm text-slate-500">{node.platform} • Influence {node.influence}</p>
              </div>
            ))}
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
