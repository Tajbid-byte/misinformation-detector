"use client";

import { FormEvent, useState } from "react";
import { Button } from "@/components/ui/Button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/Card";
import { Input, TextArea } from "@/components/ui/Input";
import { AnalysisRequest } from "@/types";

const sampleText = "Breaking: A viral post claims a new health policy has been secretly approved without public evidence. The post urges everyone to share it immediately, but provides no official source or document link.";

export function AnalysisForm({ onSubmit, loading }: { onSubmit: (payload: AnalysisRequest) => Promise<void>; loading: boolean }) {
  const [content, setContent] = useState(sampleText);
  const [contentType, setContentType] = useState<AnalysisRequest["content_type"]>("article");
  const [sourceUrl, setSourceUrl] = useState("");

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    await onSubmit({
      content,
      content_type: contentType,
      source_url: sourceUrl || undefined,
    });
  }

  return (
    <Card>
      <CardHeader><CardTitle>Content input</CardTitle></CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-4">
          <label className="block space-y-2">
            <span className="text-sm font-medium text-slate-700">Content type</span>
            <select
              className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none ring-slate-400 focus:ring-2"
              value={contentType}
              onChange={(event) => setContentType(event.target.value as AnalysisRequest["content_type"])}
            >
              <option value="article">Article</option>
              <option value="social_post">Social post</option>
              <option value="claim">Single claim</option>
              <option value="transcript">Transcript</option>
            </select>
          </label>

          <label className="block space-y-2">
            <span className="text-sm font-medium text-slate-700">Source URL optional</span>
            <Input placeholder="https://example.com/news-story" value={sourceUrl} onChange={(event) => setSourceUrl(event.target.value)} />
          </label>

          <label className="block space-y-2">
            <span className="text-sm font-medium text-slate-700">Text to analyze</span>
            <TextArea value={content} onChange={(event) => setContent(event.target.value)} placeholder="Paste article, post, or claim here..." />
          </label>

          <Button type="submit" disabled={loading || content.trim().length < 20}>
            {loading ? "Analyzing..." : "Analyze credibility"}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
