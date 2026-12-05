import { useEffect, useState } from 'react'

export type Row = Record<string, unknown>
export const api = '/api'
export const repo = 'https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima'
export const format = (value: number, digits = 0) => value.toLocaleString('es-MX', { maximumFractionDigits: digits, minimumFractionDigits: digits })
export const period = (r: Row) => `${r['año'] ?? r['Año'] ?? r.anio}-T${r.trimestre ?? r.Trimestre}`
export const municipality = (r: Row) => String(r.municipio ?? r.Municipio ?? '')
export const normalize = (value: string) => value.normalize('NFD').replace(/\p{Diacritic}/gu, '').trim().toLowerCase()
export type Cut = 'historico' | 'operativo'
export const cutLabel = (cut: Cut) => cut === 'historico' ? 'Corte histórico · E3' : 'Último procesamiento disponible'
export const cutResource = (id: string, cut: Cut) => `${resource(id)}?corte=${cut}`
export function readableDate(value: unknown) {
  if (!value) return 'Sin fecha documentada'
  const raw = String(value)
  const compact = raw.match(/^(\d{4})(\d{2})(\d{2})T(\d{2})(\d{2})(\d{2})\d*Z$/)
  const date = new Date(compact ? `${compact[1]}-${compact[2]}-${compact[3]}T${compact[4]}:${compact[5]}:${compact[6]}Z` : raw)
  return Number.isNaN(date.getTime()) ? raw : new Intl.DateTimeFormat('es-MX', {dateStyle:'medium', timeStyle:'short', timeZone:'America/Mexico_City'}).format(date)
}

export function useData<T>(path: string, refresh = 0) {
  const [state, set] = useState<{ path: string; data?: T; error?: string }>({ path: '' })
  useEffect(() => {
    if (!path) return
    const controller = new AbortController()
    fetch(api + path, { signal: controller.signal })
      .then(async response => {
        const body = await response.json()
        if (!response.ok) throw new Error(body.detail ?? 'No se pudo consultar el recurso.')
        set({ path, data: body })
      })
      .catch(error => {
        if (!controller.signal.aborted) set({ path, error: error.message })
      })
    return () => controller.abort()
  }, [path, refresh])
  return state.path === path ? state : { path }
}

export const resource = (id: string) => '/recursos/' + id
export function sumBy(rows: Row[], label: (row: Row) => string, field = 'viviendas') {
  const totals = new Map<string, number>()
  for (const row of rows) {
    const key = label(row)
    if (row[field] != null) totals.set(key, (totals.get(key) ?? 0) + Number(row[field]))
  }
  return [...totals].sort(([a], [b]) => a.localeCompare(b))
}
