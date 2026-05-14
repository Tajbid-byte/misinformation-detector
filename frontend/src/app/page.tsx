import Link from "next/link";
import { Button } from "@/components/ui/Button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Badge } from "@/components/ui/Badge";

const features = [
  "AI-assisted claim extraction",
  "Credibility and risk scoring",
  "Source reliability registry",
  "Spread pattern visualization",
  "FastAPI + Next.js deployment-ready",
];

export default function HomePage() {
  return (
    <section className="space-y-10">
      <div className="grid gap-8 lg:grid-cols-[1.1fr_0.9fr] lg:items-center">
        <div className="space-y-6">
          <Badge>Real-time misinformation intelligence</Badge>
          <h1 className="max-w-4xl text-4xl font-bold tracking-tight text-slate-950 sm:text-6xl">
            Detect risky claims before they run wild online.
          </h1>
          <p className="max-w-2xl text-lg leading-8 text-slate-600">
            Paste a news article, social post, transcript, or claim. The system extracts factual claims, checks credibility signals, scores source reliability, and maps likely spread patterns.
          </p>
          <div className="flex flex-wrap gap-3">
            <Link href="/analyze"><Button>Start analysis</Button></Link>
            <Link href="/dashboard"><Button variant="secondary">View dashboard</Button></Link>
          </div>
        </div>

        <Card className="overflow-hidden">
          <CardHeader>
            <CardTitle>Signal pipeline</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {features.map((feature, index) => (
                <div key={feature} className="flex items-center gap-4 rounded-2xl border border-slate-200 bg-white/70 p-4">
                  <span className="flex h-9 w-9 items-center justify-center rounded-full bg-slate-950 text-sm font-semibold text-white">{index + 1}</span>
                  <span className="font-medium text-slate-800">{feature}</span>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>
    </section>
  );
}
