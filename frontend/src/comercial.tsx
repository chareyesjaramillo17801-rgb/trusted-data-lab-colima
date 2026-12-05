import { useState } from 'react'
import { Database, ShieldCheck } from 'lucide-react'
import { Link } from 'react-router-dom'
import { cutLabel, format, municipality, period, readableDate, resource, sumBy, useData, type Cut, type Row } from './data'
import { Chart, Panel, Series, Table, Waiting } from './visual'

export function Comparador({ registrations, shf, dark, cut }: { registrations: Row[]; shf: Row[]; dark: boolean; cut: Cut }) {
  const municipalities = [...new Set(registrations.map(municipality))].sort()
  const years = [...new Set(registrations.map(r => Number(r['año'])))].sort((a,b) => b-a)
  const [selected, setSelected] = useState(['Manzanillo', 'Villa de Álvarez'])
  const [start, setStart] = useState(0)
  const [end, setEnd] = useState(0)
  const segments = useData<Row[]>(cut === 'operativo' ? resource('segmentos') : '')
  const year = (r:Row) => Number(r['año'] ?? r['Año'])
  const inPeriod = (r:Row) => (!start || year(r) >= start) && (!end || year(r) <= end)
  const rows = registrations.filter(inPeriod)
  const volume = rows.reduce((acc,r) => acc + Number(r.viviendas), 0)
  const chosen = selected.filter(x => municipalities.includes(x))
  const summaries = chosen.map(name => {
    const r = rows.filter(x => municipality(x) === name)
    const prices = shf.filter(x => municipality(x) === name && inPeriod(x)).sort((a,b) => period(a).localeCompare(period(b)))
    const last = prices.at(-1)
    const previous = last && shf.find(x => municipality(x) === name && year(x) === year(last)-1 && x.Trimestre === last.Trimestre)
    const series = sumBy(r, period)
    return { name, r, last, previous, series, total:r.length ? r.reduce((n,x)=>n+Number(x.viviendas),0) : null }
  })
  const periods = [...new Set(summaries.flatMap(s => s.series.map(([p]) => p)))].sort()
  const reset = () => { setSelected(['Manzanillo','Villa de Álvarez']); setStart(0); setEnd(0) }
  return <>
    <div className="filters"><label>Desde <select value={start} onChange={e=>setStart(Number(e.target.value))}><option value={0}>Primer año</option>{years.map(y=><option key={y}>{y}</option>)}</select></label>
      <label>Hasta <select value={end} onChange={e=>setEnd(Number(e.target.value))}><option value={0}>Último año</option>{years.map(y=><option key={y}>{y}</option>)}</select></label><button onClick={reset}>Restablecer filtros</button></div>
    <fieldset className="compare-options"><legend>Selecciona hasta cuatro municipios</legend>{municipalities.map(name => <label key={name}><input type="checkbox" checked={chosen.includes(name)} disabled={!chosen.includes(name) && chosen.length >= 4} onChange={()=>setSelected(chosen.includes(name) ? chosen.filter(x=>x!==name) : [...chosen,name])}/>{name}</label>)}</fieldset>
    {start > 0 && end > 0 && start > end && <p className="empty">El año inicial debe ser anterior o igual al año final.</p>}
    {!chosen.length && <p className="empty">Selecciona municipios para comparar.</p>}
    <div className="bento">{summaries.map(({name, r, last, previous, series, total}) => <Panel key={name} title={name}><dl>
      <div><dt>Viviendas registradas</dt><dd>{total === null ? 'Sin datos' : format(total)}</dd></div>
      <div><dt>Participación en los registros del periodo</dt><dd>{total !== null && volume ? format(total/volume*100,1)+'%' : 'Sin datos'}</dd></div>
      <div><dt>Trimestres con registros</dt><dd>{series.length ? `${series.length} · ${series[0][0]} a ${series.at(-1)?.[0]}` : 'Sin datos'}</dd></div>
      <div><dt>Último índice municipal SHF</dt><dd>{last ? `${format(Number(last.Indice),2)} · ${period(last)}` : 'Sin cobertura en la selección'}</dd></div>
      <div><dt>Variación interanual SHF</dt><dd>{last && previous && Number(previous.Indice) ? format((Number(last.Indice)/Number(previous.Indice)-1)*100,2)+'%' : 'Sin par comparable'}</dd></div>
    </dl><Table rows={r} label="Registros originales" /></Panel>)}</div>
    <div className="bento">
      <Panel title="Volumen observado" note="SNIIV · viviendas registradas en el periodo común. Un municipio sin datos se omite en las barras."><Series data={summaries.flatMap(s=>s.total===null?[]:[[s.name,s.total]])} dark={dark} label="Comparación del volumen de viviendas registradas" bars /></Panel>
      <Panel title="Evolución por municipio" note="SNIIV · la línea se interrumpe si no hay registro del municipio para el trimestre mostrado.">
        {periods.length ? <Chart dark={dark} label="Series de vivienda registradas por municipio" option={{legend:{},dataZoom:[{type:'inside'}],xAxis:{type:'category',data:periods,axisLabel:{hideOverlap:true}},yAxis:{type:'value'},series:summaries.map(s=>({name:s.name,type:'line',showSymbol:false,connectNulls:false,data:periods.map(p=>new Map(s.series).get(p) ?? null)}))}} /> : <p className="empty">Sin observaciones para comparar.</p>}
      </Panel>
    </div>
    <Panel title="Composición por segmento" note="SNIIV · producto de Plata del procesamiento local.">
      {cut === 'historico' ? <p>Este desglose está disponible en la modalidad de último procesamiento. El paquete histórico trimestral no incluye el segmento.</p> :
       <Waiting {...segments}><div className="bento">{chosen.map(name => <div key={name}><h3>{name}</h3><Segments rows={(segments.data??[]).filter(r=>municipality(r)===name && inPeriod(r))} dark={dark} /></div>)}</div></Waiting>}
    </Panel>
  </>
}

export function Segments({ rows, dark }: { rows: Row[]; dark: boolean }) {
  const values = sumBy(rows, r=>String(r.segmento ?? 'Sin clasificación'))
  const total = values.reduce((n,[,v])=>n+v,0)
  return total ? <><Chart dark={dark} label="Composición por segmento de vivienda" option={{color:dark?['#2dd4bf','#38bdf8','#a78bfa','#fbbf24']:['#0d8278','#2663a9','#7954b3','#a35913'],tooltip:{trigger:'item',formatter:'{b}: {c} ({d}%)'},legend:{bottom:0,type:'scroll'},series:[{type:'pie',radius:['47%','69%'],center:['50%','43%'],label:{show:false},data:values.map(([name,value])=>({name,value}))}]}} /><Table rows={values.map(([segmento,viviendas])=>({segmento,viviendas,participacion:format(viviendas/total*100,1)+'%'}))}/></> : <p className="empty">Sin volumen disponible para calcular la composición.</p>
}

export function Fuentes({ cut, processing }: { cut: Cut; processing?: unknown }) {
  const catalog = useData<{generado_utc:string}>(resource('catalogo'))
  return <><div className="source-banner"><Database size={26}/><div><strong>{cutLabel(cut)}</strong><p>{cut==='historico' ? `Publicación generada el ${readableDate(catalog.data?.generado_utc)}` : `Procesamiento del ${readableDate(processing)}`}. Las fechas de procesamiento son distintas de los periodos de observación.</p></div></div>
    <div className="bento">
      <Panel title="SNIIV · Registros de vivienda"><p>Actividad habitacional registrada por periodo y municipio. Hay meses ausentes y municipios sin datos. Para conocer propiedades disponibles o ventas se necesitan otras fuentes.</p><a href="https://sniiv.sedatu.gob.mx/">Consultar SNIIV</a></Panel>
      <Panel title="SHF · Índice de vivienda"><p>Describe cambios en el índice de precios de vivienda. La publicación llega al segundo trimestre de 2026 y ofrece series municipales para Manzanillo y Villa de Álvarez.</p><a href="https://www.gob.mx/shf">Consultar SHF</a></Panel>
      <Panel title="INEGI · Límites municipales"><p>La geometría oficial permite ubicar los diez municipios de Colima. Los indicadores se muestran a nivel municipal.</p><a href="https://www.inegi.org.mx/">Consultar INEGI</a></Panel>
      <Panel title="Verificación y alcance"><p>El proyecto conserva linaje, validaciones, archivos originales y huellas SHA256. El Sello TDL fue solicitado. Su otorgamiento sigue pendiente.</p><Link className="inline" to="/calidad"><ShieldCheck size={18}/> Ver evidencia de calidad</Link></Panel>
    </div></>
}

