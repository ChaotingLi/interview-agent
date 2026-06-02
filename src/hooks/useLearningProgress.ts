import { useState, useEffect, useCallback } from 'react';
import { supabase } from '../lib/supabase';
import type { CategoryProgress } from '../types';

interface ProgressMap {
  [categoryKey: string]: Set<number>;
}

export function useLearningProgress(userId: string) {
  const [progressMap, setProgressMap] = useState<ProgressMap>({});
  const [loaded, setLoaded] = useState(false);

  const loadProgress = useCallback(async () => {
    if (!userId) return;
    const { data } = await supabase
      .from('learning_progress')
      .select('category_key, question_index')
      .eq('user_id', userId);

    const map: ProgressMap = {};
    if (data) {
      for (const row of data) {
        if (!map[row.category_key]) {
          map[row.category_key] = new Set();
        }
        map[row.category_key].add(row.question_index);
      }
    }
    setProgressMap(map);
    setLoaded(true);
  }, [userId]);

  useEffect(() => {
    setProgressMap({});
    setLoaded(false);
    loadProgress();
  }, [loadProgress]);

  const markLearned = useCallback(async (categoryKey: string, questionIndex: number) => {
    // Optimistic local update
    setProgressMap(prev => {
      const updated = { ...prev };
      if (!updated[categoryKey]) {
        updated[categoryKey] = new Set();
      }
      updated[categoryKey] = new Set(updated[categoryKey]);
      updated[categoryKey].add(questionIndex);
      return updated;
    });

    await supabase
      .from('learning_progress')
      .upsert(
        { user_id: userId, category_key: categoryKey, question_index: questionIndex },
        { onConflict: 'user_id,category_key,question_index' }
      );
  }, [userId]);

  const getCategoryProgress = useCallback((categoryKey: string, total: number): CategoryProgress => {
    if (total === 0) {
      return { learned: 0, total: 0, percentage: 0 };
    }
    const learned = progressMap[categoryKey]?.size ?? 0;
    const clamped = Math.min(learned, total);
    return {
      learned: clamped,
      total,
      percentage: Math.round((clamped / total) * 100),
    };
  }, [progressMap]);

  const getUnlearnedIndices = useCallback((categoryKey: string, total: number): number[] => {
    if (total === 0) return [];
    const learnedSet = progressMap[categoryKey] || new Set();
    return Array.from({ length: total }, (_, i) => i).filter(i => !learnedSet.has(i));
  }, [progressMap]);

  const resetCategoryProgress = useCallback(async (categoryKey: string) => {
    setProgressMap(prev => {
      const updated = { ...prev };
      delete updated[categoryKey];
      return updated;
    });

    await supabase
      .from('learning_progress')
      .delete()
      .eq('user_id', userId)
      .eq('category_key', categoryKey);
  }, [userId]);

  const resetAllProgress = useCallback(async () => {
    setProgressMap({});

    await supabase
      .from('learning_progress')
      .delete()
      .eq('user_id', userId);
  }, [userId]);

  return {
    loaded,
    markLearned,
    getCategoryProgress,
    getUnlearnedIndices,
    resetCategoryProgress,
    resetAllProgress,
    refreshProgress: loadProgress,
  };
}