export interface Question {
  question: string;
  answer: string;
  keywords: string[];
}

export interface Category {
  category: string;
  category_key: string;
  url: string;
  count: number;
  questions: Question[];
}

export interface CategorySummary {
  category: string;
  category_key: string;
  count: number;
}

export interface JobRole {
  id: string;
  name: string;
  icon: string;
  description: string;
}

export interface ScoreResult {
  accuracy: number;
  completeness: number;
  logic: number;
  depth: number;
  totalScore: number;
  feedback: string;
}

export type InterviewState = 'role' | 'category' | 'answering' | 'scoring' | 'scored' | 'learning';

export interface CategoryProgress {
  learned: number;
  total: number;
  percentage: number;
}