export type AnalysisRequest = {
  content: string;
  content_type: "article" | "social_post" | "claim" | "transcript";
  source_url?: string;
};

export type ClaimCheck = {
  claim: string;
  verdict: "supported" | "misleading" | "false" | "unverified" | "mixed";
  confidence: number;
  explanation: string;
  suggested_verification_sources: string[];
};

export type CredibilityScore = {
  overall_score: number;
  label: "High" | "Medium" | "Low" | "Very Low";
  risk_level: "low" | "moderate" | "high" | "critical";
  reasons: string[];
};

export type SourceReliability = {
  source_name: string;
  domain?: string | null;
  reliability_score: number;
  bias_or_context: string;
  notes: string;
};

export type SpreadNode = {
  id: string;
  label: string;
  platform: string;
  influence: number;
};

export type SpreadEdge = {
  source: string;
  target: string;
  weight: number;
};

export type SpreadPattern = {
  summary: string;
  virality_score: number;
  nodes: SpreadNode[];
  edges: SpreadEdge[];
};

export type AnalysisResponse = {
  analysis_id: string;
  content_type: string;
  summary: string;
  credibility: CredibilityScore;
  claims: ClaimCheck[];
  source_reliability: SourceReliability;
  spread_pattern: SpreadPattern;
  recommendations: string[];
  created_at: string;
};

export type TrustedSource = {
  name: string;
  domain: string;
  category: string;
  reliability_score: number;
  notes: string;
};

export type DashboardStats = {
  total_analyses: number;
  high_risk_items: number;
  average_credibility_score: number;
  common_verdicts: Record<string, number>;
  recent_items: AnalysisResponse[];
};
