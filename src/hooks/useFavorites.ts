import { useState, useEffect, useCallback } from 'react'
import { supabase } from '../lib/supabase'

interface FavoriteEntry {
  categoryKey: string
  questionIndex: number
}

export function useFavorites(userId: string) {
  const [favoriteSet, setFavoriteSet] = useState<Set<string>>(new Set())
  const [favoriteList, setFavoriteList] = useState<FavoriteEntry[]>([])
  const [loaded, setLoaded] = useState(false)

  const loadFavorites = useCallback(async () => {
    if (!userId) return
    const { data, error } = await supabase
      .from('favorites')
      .select('category_key, question_index')
      .eq('user_id', userId)

    if (error) {
      console.error('加载收藏失败:', error.message)
      setLoaded(true)
      return
    }

    const set = new Set<string>()
    const list: FavoriteEntry[] = []
    if (data) {
      for (const row of data) {
        const key = `${row.category_key}_${row.question_index}`
        set.add(key)
        list.push({ categoryKey: row.category_key, questionIndex: row.question_index })
      }
    }
    setFavoriteSet(set)
    setFavoriteList(list)
    setLoaded(true)
  }, [userId])

  useEffect(() => {
    loadFavorites()
  }, [loadFavorites])

  const makeKey = (categoryKey: string, questionIndex: number) =>
    `${categoryKey}_${questionIndex}`

  const isFavorite = useCallback((categoryKey: string, questionIndex: number) => {
    return favoriteSet.has(makeKey(categoryKey, questionIndex))
  }, [favoriteSet])

  const toggleFavorite = useCallback(async (categoryKey: string, questionIndex: number) => {
    const key = makeKey(categoryKey, questionIndex)
    const wasFav = favoriteSet.has(key)

    const nextSet = new Set(favoriteSet)
    const nextList = [...favoriteList]
    if (wasFav) {
      nextSet.delete(key)
      const idx = nextList.findIndex(
        e => e.categoryKey === categoryKey && e.questionIndex === questionIndex
      )
      if (idx >= 0) nextList.splice(idx, 1)
    } else {
      nextSet.add(key)
      nextList.push({ categoryKey, questionIndex })
    }
    setFavoriteSet(nextSet)
    setFavoriteList(nextList)

    if (wasFav) {
      const { error } = await supabase
        .from('favorites')
        .delete()
        .eq('user_id', userId)
        .eq('category_key', categoryKey)
        .eq('question_index', questionIndex)
      if (error) {
        console.error('取消收藏失败:', error.message)
        loadFavorites()
      }
    } else {
      const { error } = await supabase
        .from('favorites')
        .upsert(
          { user_id: userId, category_key: categoryKey, question_index: questionIndex },
          { onConflict: 'user_id,category_key,question_index' }
        )
      if (error) {
        console.error('收藏失败:', error.message)
        loadFavorites()
      }
    }
  }, [favoriteSet, favoriteList, userId, loadFavorites])

  return {
    loaded,
    isFavorite,
    toggleFavorite,
    favoriteList,
    refreshFavorites: loadFavorites,
  }
}
