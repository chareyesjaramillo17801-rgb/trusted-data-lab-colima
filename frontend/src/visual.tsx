import { type ReactNode, useEffect, useRef, useState } from 'react'
import { init, use, type EChartsCoreOption } from 'echarts/core'
import { BarChart, HeatmapChart, LineChart, PieChart, ScatterChart } from 'echarts/charts'
import { DataZoomComponent, GridComponent, LegendComponent, TooltipComponent, VisualMapComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'
import { GeoJSON, LayerGroup, LayersControl, MapContainer, TileLayer } from 'react-leaflet'
import type { FeatureCollection, Feature, Geometry } from 'geojson'
import { format, normalize, type Row } from './data'

use([BarChart, HeatmapChart, LineChart, PieChart, ScatterChart, DataZoomComponent, GridComponent, LegendComponent, TooltipComponent, VisualMapComponent, CanvasRenderer])

export function Panel({ title, note, children }: { title: string; note?: string; children: ReactNode }) {
  return <section className="panel"><h2>{title}</h2>{children}{note && <p className="note">{note}</p>}</section>
}

export function Waiting({ error, data, children }: { error?: string; data?: unknown; children: ReactNode }) {
  if (error) return <p className="empty" role="status">{error}</p>
  if (!data) return <div className="skeleton" aria-label="Cargando datos" />
  return children
}

export function Table({ rows, label = 'Consultar tabla' }: { rows: Row[]; label?: string }) {
  if (!rows.length) return <p className="note">Sin datos para esta selección.</p>
  const headers = Object.keys(rows[0])
  return <details><summary>{label} · {rows.length} filas</summary><div className="table-wrap"><table><thead><tr>{headers.map(k => <th key={k}>{k}</th>)}</tr></thead><tbody>{rows.map((r, i) => <tr key={i}>{headers.map(k => <td key={k}>{r[k] == null ? '—' : typeof r[k] === 'object' ? JSON.stringify(r[k]) : String(r[k])}</td>)}</tr>)}</tbody></table></div></details>
}

export function Chart({ option, dark, label, height = 270 }: { option: EChartsCoreOption; dark: boolean; label: string; height?: number }) {
  const target = useRef<HTMLDivElement>(null)
  useEffect(() => {
    if (!target.current) return
    const chart = init(target.current, dark ? 'dark' : undefined)
    chart.setOption({
      backgroundColor: 'transparent', color: dark ? ['#38bdf8', '#2dd4bf', '#a78bfa'] : ['#2563eb', '#0d9488', '#8b5cf6'],
      animation: !matchMedia('(prefers-reduced-motion: reduce)').matches,
      tooltip: { trigger: 'axis' }, grid: { left: 66, right: 22, top: 35, bottom: 48 }, ...option,
    })
    const observer = new ResizeObserver(() => chart.resize())
    observer.observe(target.current)
    return () => { observer.disconnect(); chart.dispose() }
  }, [option, dark])
  return <div ref={target} role="img" aria-label={label} style={{ height, width: '100%' }} />
}

export function Series({ data, dark, label, bars = false }: { data: [string, number][]; dark: boolean; label: string; bars?: boolean }) {
  if (!data.length) return <p className="empty">Sin datos para la selección.</p>
  return <Chart dark={dark} label={label} option={{
    color: [dark ? '#2dd4bf' : '#0d8278'],
    grid: {left: 12, right: 60, top: 20, bottom: 30, containLabel: true},
    xAxis: bars ? {type:'value'} : { type: 'category', data: data.map(([name]) => name), axisLabel: { hideOverlap: true } },
    yAxis: bars ? {type:'category', inverse:true, data:data.map(([name]) => name), axisLabel:{interval:0}} : { type: 'value', scale:true },
    dataZoom: data.length > 14 ? [{ type: 'inside' }, { type: 'slider', height: 15, bottom: 8 }] : [],
    series: [{ type: bars ? 'bar' : 'line', data: data.map(([, n]) => n), showSymbol: false, areaStyle: bars ? undefined : { opacity: .1 }, label:bars ? {show:true,position:'right',formatter:({value}:{value:number})=>format(value,Number.isInteger(value)?0:2)} : undefined }],
  }} />
}

export const featureName = (feature: Feature) => String(feature.properties?.municipio_inegi ?? '')
export function TerritoryMap({ geo, values, selected, onSelect, preview = false }: {
  geo: FeatureCollection<Geometry>; values: Map<string, number>; selected?: string; onSelect?: (name: string) => void; preview?: boolean
}) {
  const max = Math.max(1, ...[...values.values()].map(Math.abs))
  const [tiles, setTiles] = useState<'loading'|'ready'|'error'|'off'>('loading')
  const tileEvents = {loading:()=>setTiles('loading'),tileload:()=>setTiles(s=>s==='error'?s:'ready'),tileerror:()=>setTiles('error'),remove:()=>setTiles('off')}
  return <div className="map-box"><MapContainer center={[19.27, -103.94]} zoom={preview ? 8 : 9} scrollWheelZoom={!preview} className={preview ? 'leaflet preview' : 'leaflet'}>
    <LayersControl position="topright">
      <LayersControl.BaseLayer checked name="Calles">
        <TileLayer eventHandlers={tileEvents} className="street-layer" attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' url="https://tile.openstreetmap.org/{z}/{x}/{y}.png" maxZoom={19} />
      </LayersControl.BaseLayer>
      {!preview && <LayersControl.BaseLayer name="Satélite">
        <TileLayer eventHandlers={tileEvents} attribution="Tiles © Esri, Maxar, Earthstar Geographics y colaboradores" url="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}" />
      </LayersControl.BaseLayer>}
      <LayersControl.BaseLayer name="Solo límites INEGI"><LayerGroup /></LayersControl.BaseLayer>
      <LayersControl.Overlay checked name="Municipios INEGI">
        <GeoJSON key={JSON.stringify([...values]) + selected} data={geo} style={feature => {
          const name = feature ? featureName(feature) : ''
          const value = values.get(normalize(name))
            return { color: selected === name ? '#f59e0b' : '#61a4dc', weight: selected === name ? 3 : 1.7,
            fillColor: value == null ? '#94a3b8' : value < 0 ? '#8b5cf6' : '#2563eb',
            fillOpacity: value == null ? .2 : .25 + .55 * Math.abs(value) / max }
        }} onEachFeature={(feature, layer) => {
          const name = featureName(feature)
          const value = values.get(normalize(name))
          const tip = document.createElement('span')
          tip.textContent = `${name} · ${value == null ? 'Sin datos' : format(value, 2)}`
          layer.bindTooltip(tip)
          const popup = document.createElement('span')
          popup.textContent = tip.textContent
          layer.bindPopup(popup)
          if (onSelect) layer.on('click', () => onSelect(name))
        }} />
      </LayersControl.Overlay>
    </LayersControl>
  </MapContainer>{!preview && <p className="map-legend"><span/> Escala de intensidad · 0 a {format(max, Number.isInteger(max) ? 0 : 2)} <i/> Sin cobertura</p>}
  {tiles === 'loading' && <p className="note" role="status">Cargando fondo cartográfico. Los límites municipales ya están disponibles.</p>}
  {tiles === 'error' && <p className="note" role="status">El proveedor no respondió para todas las teselas. Puedes seleccionar «Solo límites INEGI» y seguir explorando.</p>}</div>
}
