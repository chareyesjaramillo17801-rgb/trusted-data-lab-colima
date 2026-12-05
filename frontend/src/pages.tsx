import { useEffect, useState } from 'react'
import { ArrowDownToLine, ArrowRight, Building2, ChartNoAxesCombined, MapPin, RefreshCw, ShieldCheck } from 'lucide-react'
import { Link } from 'react-router-dom'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import type { FeatureCollection, Geometry } from 'geojson'
import { api, cutLabel, format, municipality, normalize, period, readableDate, repo, resource, sumBy, useData, type Cut, type Row } from './data'
import { Segments } from './comercial'
import { Chart, featureName, Panel, Series, Table, TerritoryMap, Waiting } from './visual'

const totals = (rows: Row[]) => sumBy(rows, municipality).sort((a, b) => b[1] - a[1])
const year = (r: Row) => Number(r['año'] ?? r['Año'] ?? r.anio)
const shfSeries = (rows: Row[]) => rows.map(r => [period(r), Number(r.Indice)] as [string, number]).sort(([a], [b]) => a.localeCompare(b))
type MarketProps = { registrations: Row[]; shf: Row[]; dark: boolean; cut?: Cut }

function Coverage({cut='historico', full=false}:{cut?:Cut;full?:boolean}) {
  const {data,error} = useData<{periodo:string;meses_observados:number;meses:string[]}[]>(`/cobertura-temporal?corte=${cut}`)
  const partial = (data ?? []).filter(x=>x.meses_observados<3)
  const last = data?.at(-1)
  if (error) return <p className="note">Cobertura mensual sin verificar para este corte.</p>
  if (!last) return null
  return <><p className="note">Último trimestre observado: <strong>{last.periodo}</strong>{last.meses_observados<3 ? ` · parcial (${last.meses_observados}/3 meses: ${last.meses.join(', ')})` : ' · tres meses con evidencia'}.</p>{full && partial.length>0 && <Table rows={partial.map(x=>({trimestre:x.periodo,meses_observados:x.meses_observados,meses:x.meses.join(', ')}))} label="Trimestres con evidencia mensual parcial · agregado estatal"/>}</>
}

export function Home({ registrations, shf, dark, cut = 'historico' }: MarketProps) {
  const geo = useData<FeatureCollection<Geometry>>(resource('mapa'))
  const ranking = totals(registrations)
  const state = shfSeries(shf.filter(r => r.nivel_geografico === 'estatal'))
  const last = state.at(-1)
  const prior = last && state.find(([label]) => label === (Number(last[0].slice(0, 4)) - 1) + last[0].slice(4))
  const volume = ranking.reduce((n,[,v])=>n+v,0)
  const topThree = ranking.slice(0,3)
  const dates = sumBy(registrations, period)
  const cards = [
    [Building2, 'Viviendas registradas', format(volume), `${dates[0]?.[0] ?? '—'} a ${dates.at(-1)?.[0] ?? '—'} · SNIIV`],
    [MapPin, 'Municipios con registros', format(ranking.length), 'SNIIV · cobertura observada'],
    [ChartNoAxesCombined, 'Índice SHF estatal', last ? format(last[1], 2) : '—', last?.[0] ?? 'SHF'],
    [ChartNoAxesCombined, 'Variación interanual SHF', last && prior ? format((last[1] / prior[1] - 1) * 100, 2) + '%' : '—', 'Mismo trimestre del año anterior'],
  ] as const
  return <>
    <section className="hero">
      <div className="architecture" aria-hidden="true"><i/><i/><i/><i/><i/><i/></div>
      <div className="hero-content"><p className="eyebrow">TDL HABITAT · INTELIGENCIA DE MERCADO</p>
        <h1>Qué está pasando con la vivienda en Colima</h1>
        <p>Encuentra dónde se concentra la actividad habitacional, compara municipios y decide qué plazas merece la pena estudiar.</p>
        <div className="actions"><Link className="primary" to="/mercado">Ver panorama <ArrowRight size={16}/></Link><Link to="/comparador">Comparar municipios</Link><Link to="/territorio">Explorar el mapa</Link></div>
      </div>
    </section>
    <div className="metrics">{cards.map(([Icon, label, value, source]) => <article className="metric" key={label}><Icon size={19}/><span>{label}</span><strong>{value}</strong><small>{source}</small></article>)}</div>
    <div className="executive"><span>{cutLabel(cut)}</span>{volume > 0 && <p><strong>{format(topThree.reduce((n,[,v])=>n+v,0)/volume*100,1)}%</strong> de las viviendas registradas en este corte se concentran en {topThree.map(([name])=>name).join(', ')}.</p>}<Link to="/hallazgos">Consultar hallazgos verificados de E3 <ArrowRight size={16}/></Link></div>
    <div className="bento">
      <Panel title="Actividad registrada por trimestre" note="SNIIV · La cobertura mensual varía. Los registros institucionales tienen un alcance distinto de las ventas y del inventario disponible."><Series data={sumBy(registrations, period)} dark={dark} label="Viviendas registradas por trimestre" /><Coverage cut={cut}/></Panel>
      <Panel title="Mapa de Colima" note="Límites oficiales INEGI · intensidad según viviendas SNIIV"><Waiting {...geo}>{geo.data && <TerritoryMap geo={geo.data} values={new Map(ranking.map(([k,v]) => [normalize(k), v]))} preview />}</Waiting></Panel>
      <Panel title="Comparación municipal"><Series data={ranking.slice(0, 5)} dark={dark} label="Principales municipios por registros" bars /></Panel>
      <Panel title="Fuentes y confiabilidad"><p>SNIIV · Registro de Vivienda</p><p>SHF · Índice de Precios de la Vivienda</p><p>INEGI · Límites municipales</p><Link className="inline" to="/calidad"><ShieldCheck size={18}/> Consultar evidencia de calidad <ArrowRight size={16}/></Link></Panel>
    </div>
  </>
}

export function Market({ registrations, shf, dark, cut = 'historico' }: MarketProps) {
  const [start, setStart] = useState(2010)
  const [town, setTown] = useState('')
  const segments = useData<Row[]>(cut === 'operativo' ? resource('segmentos') : '')
  const names = [...new Set([...registrations, ...shf].map(municipality).filter(Boolean))].sort()
  const filtered = (rows: Row[]) => rows.filter(row => year(row) >= start && (!town || municipality(row) === town))
  const r = filtered(registrations)
  const prices = filtered(shf).filter(x => town || x.nivel_geografico === 'estatal')
  const series = shfSeries(prices)
  const last = series.at(-1)
  const previous = last && series.find(([k]) => k === (Number(last[0].slice(0, 4)) - 1) + last[0].slice(4))
  return <><div className="filters"><label>Municipio <select value={town} onChange={e => setTown(e.target.value)}><option value="">Colima · vista estatal</option>{names.map(n => <option key={n}>{n}</option>)}</select></label><label>Desde <select value={start} onChange={e => setStart(Number(e.target.value))}>{[...new Set([...registrations,...shf].map(year))].sort((a,b)=>a-b).map(y => <option key={y}>{y}</option>)}</select></label><button onClick={()=>{setTown('');setStart(2010)}}>Restablecer filtros</button></div>
    <div className="bento"><Panel title="Viviendas registradas" note="SNIIV · conteos por trimestre"><Series data={sumBy(r, period)} dark={dark} label="Registros trimestrales SNIIV" /><Coverage cut={cut} full/><Table rows={r} /></Panel>
    <Panel title="Índice SHF" note="SHF · puntos de índice"><Series data={series} dark={dark} label="Índice trimestral SHF" />{last && previous && <p>Variación interanual al {last[0]} · <strong>{format((last[1] / previous[1] - 1) * 100, 2)}%</strong></p>}<Table rows={prices} /></Panel>
    <Panel title="Comparación de municipios"><Series data={totals(registrations.filter(x => year(x) >= start))} dark={dark} label="Comparación municipal a partir del año elegido" bars /></Panel>
    <Panel title="Segmentos de vivienda" note="SNIIV · proporción del volumen registrado"><>{cut === 'historico' ? <p>Selecciona «Último procesamiento disponible» para consultar el desglose de la fuente local. El paquete histórico trimestral conserva el total por municipio.</p> : <Waiting {...segments}><Segments rows={filtered(segments.data ?? [])} dark={dark}/></Waiting>}</></Panel></div>
  </>
}

export function Territory({ registrations, shf, dark }: MarketProps) {
  const geo = useData<FeatureCollection<Geometry>>(resource('mapa'))
  const [selected, setSelected] = useState('')
  const [metric, setMetric] = useState('registros')
  const [yearFilter, setYear] = useState(0)
  const forPeriod = (row: Row) => !yearFilter || year(row) === yearFilter
  const r = registrations.filter(forPeriod)
  const s = shf.filter(x => forPeriod(x) && municipality(x)).sort((a,b) => period(a).localeCompare(period(b)))
  const values = new Map(metric === 'registros' ? totals(r).map(([k,v]) => [normalize(k), v]) :
    s.map(row => [normalize(municipality(row)), Number(row.Indice)]))
  const selectedRows = r.filter(row => normalize(municipality(row)) === normalize(selected))
  const last = s.filter(row => normalize(municipality(row)) === normalize(selected)).at(-1)
  return <><div className="filters"><label>Indicador <select value={metric} onChange={e => setMetric(e.target.value)}><option value="registros">Viviendas registradas</option><option value="shf">Último índice SHF</option></select></label><label>Año <select value={yearFilter} onChange={e => setYear(Number(e.target.value))}><option value="0">Serie completa</option>{[...new Set([...registrations, ...shf].map(year))].sort((a,b) => b-a).map(y => <option key={y}>{y}</option>)}</select></label></div>
    <div className="territory"><Panel title="Municipios de Colima" note="Azul · mayor intensidad con mayor valor. Gris · sin datos. Un cero observado conserva el color del indicador."><Waiting {...geo}>{geo.data && <TerritoryMap geo={geo.data} values={values} selected={selected} onSelect={setSelected} />}</Waiting></Panel>
      <Panel title="Perfil municipal"><label>Municipio <select value={selected} onChange={e => setSelected(e.target.value)}><option value="">Seleccionar</option>{geo.data?.features.map(featureName).sort().map(n => <option key={n}>{n}</option>)}</select></label>
      {selected && <><h3>{selected}</h3><p>Viviendas registradas · <strong>{selectedRows.length ? format(selectedRows.reduce((n,x) => n + Number(x.viviendas), 0)) : 'Sin datos'}</strong></p><p>Índice SHF · <strong>{last ? `${format(Number(last.Indice), 2)} · ${period(last)}` : 'Sin datos'}</strong></p><Series data={sumBy(selectedRows, period)} dark={dark} label="Serie municipal SNIIV" /></>}</Panel></div></>
}

export function Forecast({ shf, dark }: Pick<MarketProps, 'shf' | 'dark'>) {
  const models = useData<Row[]>(resource('modelos'))
  const forecasts = useData<Row[]>(resource('pronosticos'))
  const [town, setTown] = useState('Manzanillo')
  const history = shfSeries(shf.filter(x => municipality(x) === town)).slice(-16)
  const future = (forecasts.data ?? []).filter(x => municipality(x) === town)
  const sample = models.data?.find(x => municipality(x) === town)
  const gaps = history.map(() => null)
  return <><Panel title="Pronósticos exploratorios" note="ARIMA aporta bandas paramétricas condicionadas al modelo. Holt usa bandas empíricas de backtesting. Su cobertura real no está acreditada y en Villa de Álvarez se observó autocorrelación residual."><label>Municipio <select value={town} onChange={e => setTown(e.target.value)}><option>Manzanillo</option><option>Villa de Álvarez</option></select></label>
    <p>La proyección histórica sirve como escenario de referencia para planear un estudio de comparables. El índice se expresa en puntos y no estima precios individuales.</p>
    {sample && <p className="note">Serie observada E3 hasta {history.at(-1)?.[0]} · horizonte mostrado de {future.length} trimestres.</p>}
    <Waiting {...forecasts}><Chart dark={dark} label="Serie observada, pronóstico y bandas" option={{
      legend: {data:['Observado','Proyección','Rango publicado']}, xAxis: { type:'category', data:[...history.map(x => x[0]), ...future.map(x => String(x.periodo).replace(/^(\d{4})-?Q/, '$1-T'))], axisLabel:{hideOverlap:true}}, yAxis:{scale:true},
      series:[
        {name:'Observado',type:'line',data:history.map(x => x[1]),showSymbol:false},
        {name:'Base',type:'line',stack:'rango',data:[...gaps,...future.map(x => x.banda_inferior_aproximada == null ? null : Number(x.banda_inferior_aproximada))],lineStyle:{opacity:0},showSymbol:false,tooltip:{show:false},silent:true},
        {name:'Rango publicado',type:'line',stack:'rango',data:[...gaps,...future.map(x => x.banda_inferior_aproximada == null || x.banda_superior_aproximada == null ? null : Number(x.banda_superior_aproximada)-Number(x.banda_inferior_aproximada))],lineStyle:{opacity:0},areaStyle:{opacity:.2,color:'#0d9488'},showSymbol:false,tooltip:{show:false},silent:true},
        {name:'Proyección',type:'line',data:[...gaps,...future.map(x => x.pronostico == null ? null : Number(x.pronostico))],lineStyle:{type:'dashed'},itemStyle:{color:'#0d9488'}},
      ],
    }} /><Table rows={future} /></Waiting>
    {forecasts.error && <a href={`${repo}/blob/e3/docs/E1/ENTREGA.md`}>Consultar evaluación de pronósticos E1</a>}</Panel>
    <Link to="/modelos">Consultar evaluación de modelos en el centro técnico</Link></>
}

export function ModelEvidence() {
  const models = useData<Row[]>(resource('modelos'))
  const diagnostics = useData<Row[]>(resource('diagnosticos'))
  return <><Panel title="Comparación de modelos por municipio"><Waiting {...models}><Table rows={models.data ?? []}/></Waiting></Panel><Panel title="Diagnósticos de series"><Waiting {...diagnostics}><Table rows={diagnostics.data ?? []}/></Waiting></Panel></>
}

const descriptions:Record<string,string> = {anova_2_3:'ANOVA · diseño factorial de tres factores', pca_varianza:'Varianza explicada por componente', pca_puntuaciones:'Puntuaciones de componentes principales', manova_resultados:'Comparación multivariada · estadísticos MANOVA', resumen_pca:'Resumen del análisis de componentes principales', manova_descriptivos:'Estadísticos descriptivos por municipio', correlacion_definitiva:'Matriz de correlación', covarianza_definitiva:'Matriz de covarianza', resumen_manova:'Resumen de la comparación multivariada'}
const label = (key: string) => descriptions[key] ?? key.replaceAll('_', ' ')
type Entry = { id: string; tipo: string }
export function Evidence({ group, dark }: { group: string; dark: boolean }) {
  const index = useData<Record<string, Entry[]>>('/inventario')
  const options = index.data?.[group] ?? []
  const [id, setId] = useState('')
  const current = options.find(x => x.id === id) ?? options.find(x => x.id === (group === 'estadistica-e3' ? 'pca_varianza' : 'anova_2_3')) ?? options[0]
  const data = useData<Row[] | Row>(current && current.tipo !== 'png' ? resource(current.id) : '')
  const scores = useData<Row[]>(group === 'estadistica-e3' ? resource('pca_puntuaciones') : '')
  const geo = useData<FeatureCollection<Geometry>>(group === 'estadistica-e3' ? resource('mapa') : '')
  const diagnostics = useData<Row[]>(group === 'estadistica-e2' ? resource('diagnosticos') : '')
  const [factorTown, setFactorTown] = useState('')
  const [firstYear, setFirstYear] = useState(2011)
  const [quarter, setQuarter] = useState(0)
  const rows = Array.isArray(data.data) ? data.data : []
  const matrix = !!current?.id.match(/^(correlacion|covarianza)/) && rows.length > 0
  const keys = matrix ? Object.keys(rows[0]) : []
  const factors = (scores.data ?? []).filter(r => (!factorTown || municipality(r) === factorTown) && year(r) >= firstYear && (!quarter || Number(r.trimestre) === quarter))
  const scoresByTown = new Map(sumBy(factors, r => normalize(municipality(r)), 'PC1').map(([name, total]) =>
    [name, total / factors.filter(r => normalize(municipality(r)) === name).length]))
  return <>{group === 'estadistica-e3' && <Panel title="Mapa factorial interactivo" note="PCA histórico de E3. Los filtros seleccionan observaciones. El MANOVA es exploratorio por dependencia temporal y falta de normalidad multivariada.">
    <div className="filters"><label>Municipio <select value={factorTown} onChange={e => setFactorTown(e.target.value)}><option value="">Todos</option>{[...new Set((scores.data ?? []).map(municipality))].map(n => <option key={n}>{n}</option>)}</select></label><label>Desde <input type="number" min="2011" max="2026" value={firstYear} onChange={e => setFirstYear(Number(e.target.value))}/></label><label>Trimestre <select value={quarter} onChange={e => setQuarter(Number(e.target.value))}><option value="0">Todos</option>{[1,2,3,4].map(n => <option key={n}>{n}</option>)}</select></label></div>
    <Waiting {...scores}><Chart dark={dark} label="PC1 frente a PC2 por municipio" option={{legend:{},tooltip:{trigger:'item'},xAxis:{name:'PC1'},yAxis:{name:'PC2'},series:[...new Set(factors.map(municipality))].map(name => ({name,type:'scatter',data:factors.filter(x => municipality(x) === name).map(x => ({name:period(x),value:[Number(x.PC1),Number(x.PC2)]}))}))}} /></Waiting>
    <a href={`${repo}/blob/e3/docs/E3/estadistica/ANALISIS_MULTIVARIADO.md`}>Interpretación de los seis componentes y metodología</a></Panel>}
    {group === 'estadistica-e3' && <Panel title="Distribución territorial de PC1" note="Promedio de las puntuaciones originales en la selección. Azul · positivo. Violeta · negativo. Gris · sin observaciones."><Waiting {...geo}>{geo.data && <TerritoryMap geo={geo.data} values={scoresByTown} preview />}</Waiting></Panel>}
    <Panel title="Resultados originales"><Waiting {...index}>{current && <><label>Evidencia <select value={current.id} onChange={e => setId(e.target.value)}>{options.map(x => <option value={x.id} key={x.id}>{label(x.id)}</option>)}</select></label>
    {current.tipo === 'png' ? <img className="evidence-image" src={api + resource(current.id)} alt={label(current.id)} /> :
      <Waiting {...data}>{matrix && <Chart dark={dark} label="Mapa de calor de resultados originales" option={{
        tooltip:{trigger:'item'},xAxis:{type:'category',data:keys.slice(1),axisLabel:{hideOverlap:true}},yAxis:{type:'category',data:rows.map(x => String(x[keys[0]]))},visualMap:{min:Math.min(...rows.flatMap(x=>keys.slice(1).map(k=>Number(x[k])))),max:Math.max(...rows.flatMap(x=>keys.slice(1).map(k=>Number(x[k])))),show:false},series:[{type:'heatmap',data:rows.flatMap((x,i)=>keys.slice(1).map((k,j)=>[j,i,Number(x[k])]))}],
      }} />}
      {current.id === 'pca_varianza' && <Series data={rows.map(x => [String(x.componente),Number(x.varianza_explicada_pct)])} dark={dark} label="Porcentaje de varianza por componente" bars />}
      {Array.isArray(data.data) ? <Table rows={rows} label="Ver resultados originales" /> : <EvidenceObject data={data.data} id={current.id}/>}</Waiting>}</>}</Waiting></Panel>
    {group === 'estadistica-e2' && <><Panel title="Diagnósticos de series"><Waiting {...diagnostics}><Table rows={diagnostics.data ?? []}/></Waiting><p className="note">ADF evalúa evidencia de estacionariedad. Ljung–Box detecta autocorrelación residual.</p><a href={`${repo}/blob/e3/docs/E1/ENTREGA.md`}>Consultar entrega E1</a></Panel><EvidenceText id="rendimiento" title="Benchmark alternado E3" /></>}
  </>
}

export function EvidenceText({ id, title }: { id: string; title: string }) {
  const result = useData<Row>(resource(id))
  return <Panel title={title}><Waiting {...result}><EvidenceObject data={result.data} id={id}/></Waiting></Panel>
}

function EvidenceObject({data,id}:{data?:Row;id:string}) {
  if (!data) return null
  if (typeof data.texto === 'string') {
    const root = id === 'metodologia' ? 'docs/E3/estadistica/' : 'docs/E3/calidad/'
    const file = id === 'auditoria' ? 'RESPUESTA_AUDITORIA.md' : id === 'sello' ? 'SOLICITUD_SELLO_TDL.md' : 'ANALISIS_MULTIVARIADO.md'
    return <><article className="evidence-markdown"><Markdown remarkPlugins={[remarkGfm]} skipHtml urlTransform={value=>{
      if (/^https?:\/\//i.test(value) || value.startsWith('#')) return value
      if (/^[a-z][a-z0-9+.-]*:/i.test(value) || value.startsWith('//')) return ''
      const relative = new URL(value,'https://relative.invalid/'+root)
      return `${repo}/blob/e3${relative.pathname}${relative.hash}`
    }}>{data.texto}</Markdown></article><a href={`${repo}/blob/e3/${root}${file}`}>Consultar archivo original</a></>
  }
  const flat = Object.entries(data).filter(([,v])=>v === null || typeof v !== 'object')
  return <><dl>{flat.map(([k,v])=><div key={k}><dt>{label(k)}</dt><dd>{String(v ?? 'Sin datos')}</dd></div>)}</dl>
    {Object.entries(data).filter(([,v])=>v !== null && typeof v === 'object').filter(([k])=>k!=='files').map(([k,v])=><Table key={k} label={label(k)} rows={Array.isArray(v) && v.every(x=>x && typeof x==='object') ? v : Object.entries(v as Row).map(([m,value])=>({indicador:label(m),valor:value}))}/>)}
    <a href={api+resource(id)} target="_blank" rel="noreferrer">Consultar JSON original</a></>
}

type MonitorData = { consulta: Row; captura: Row; procesamiento: Row; productos: Record<string, string[]>; cuarentena: Record<string, Record<string, number>>; captura_pendiente_de_procesar:boolean }
const operationalLabels:Record<string,string> = {captured_at_utc:'Fecha de consulta',http_status:'Respuesta HTTP',records:'Registros recibidos',estado_captura:'Estado de captura',validacion:'Validación',source:'Fuente',ejecutado_utc:'Fecha de procesamiento'}
export function Monitor() {
  const [counter, setCounter] = useState(0)
  const status = useData<MonitorData>('/monitor', counter)
  useEffect(() => { const timer = setInterval(() => setCounter(n => n + 1), 30000); return () => clearInterval(timer) }, [])
  return <><Panel title="Ruta de los datos"><div className="flow">{['Fuentes','Bronce','Validación','Plata','Oro','Tablero'].map(n => <span key={n}>{n}</span>)}</div><p className="quarantine">Validación → Cuarentena</p><button onClick={() => setCounter(n => n + 1)}><RefreshCw size={16}/> Releer evidencia</button></Panel>
    <Waiting {...status}>{status.data && <>{status.data.captura_pendiente_de_procesar && <p className="empty" role="status">Hay una captura guardada que todavía no corresponde al último procesamiento mostrado.</p>}<div className="bento">{([['Última consulta', status.data.consulta],['Última captura con contenido',status.data.captura],['Último procesamiento local',status.data.procesamiento]] as const).map(([name, data]) => <Panel key={name} title={name}>{Object.keys(data).length ? <dl>{Object.entries(data).map(([k,v]) => <div key={k}><dt>{k==='captured_at_utc' && name.includes('con contenido') ? 'Fecha de captura' : operationalLabels[k] ?? label(k)}</dt><dd>{k.endsWith('_utc') ? readableDate(v) : String(v ?? 'Sin evidencia').replaceAll('_',' ')}</dd></div>)}</dl> : <p className="note">Sin evidencia local disponible. La captura con contenido requiere metadatos y su archivo de datos asociado.</p>}{name==='Último procesamiento local' && <Coverage cut="operativo"/>}</Panel>)}
    <Panel title="Productos disponibles">{Object.entries(status.data.productos).map(([k,v]) => <p key={k}>{label(k)} · {v.join(', ') || 'Sin producto local'}</p>)}<p className="note">La interfaz consulta cada 30 segundos. La captura y el procesamiento se ejecutan desde el flujo Python independiente.</p></Panel>
    <Panel title="Motivos de rechazo">{Object.keys(status.data.cuarentena).length ? Object.entries(status.data.cuarentena).map(([k,v]) => <div key={k}><h3>{label(k)}</h3>{Object.keys(v).length ? <dl>{Object.entries(v).map(([reason,n]) => <div key={reason}><dt>{reason}</dt><dd>{n}</dd></div>)}</dl> : <p className="note">Producto disponible sin rechazos.</p>}</div>) : <p className="note">Sin productos de cuarentena legibles.</p>}</Panel></div></>}</Waiting></>
}

export function Quality() {
  const availability = useData<{ventana_14_dias?:{exitosas:number;ejecuciones:number}}>(resource('disponibilidad'))
  const completeness = useData<{completitud_bruta_pct:number;completitud_aplicable_pct:number}>(resource('completitud'))
  const coverage = useData<{totals?:{percent_covered:number}}>(resource('cobertura'))
  const window = availability.data?.ventana_14_dias
  const coveragePct = coverage.data?.totals?.percent_covered
  const complete = completeness.data
  const metrics: [string,string,string][] = [
    ['Disponibilidad',window ? `${window.exitosas}/${window.ejecuciones} ejecuciones exitosas · disponibilidad temporal pendiente` : 'Disponibilidad temporal pendiente','disponibilidad'],
    ['Completitud Oro',complete ? `${format(complete.completitud_bruta_pct,2)}% bruta · ${format(complete.completitud_aplicable_pct)}% aplicable` : 'Consultar evidencia E3','completitud'],
    ['Cobertura de pruebas',coveragePct == null ? 'Consultar evidencia E3' : `${format(coveragePct,2)}% de líneas en la medición E3`,'cobertura'], ['Secretos expuestos','Cero detectados en E3','sello'],
    ['Hallazgos críticos','Cero abiertos en la auditoría E3','auditoria'], ['Reproducción independiente','Pendiente','sello'],
  ]
  const [id, setId] = useState('disponibilidad')
  return <><p className="status">Sello TDL · solicitado en E3. Indicadores de la evaluación histórica.</p><div className="metrics quality">{metrics.map(([name,state,key], index) => <article className="metric" key={name}><ShieldCheck size={21}/><span>{name}</span><b>{state}</b><span className={index===0||index===5?'quality-pending':'quality-documented'}>{index===0||index===5?'Pendiente':'Evidencia documentada'}</span><button onClick={() => setId(key)}>Ver evidencia de {name.toLowerCase()}</button></article>)}</div><EvidenceText id={id} title={label(id)} /></>
}

export function Findings({ registrations, shf, dark }: MarketProps) {
  const ranked = totals(registrations)
  const first = ranked.slice(0,3)
  const score = first.reduce((n,[,v])=>n+v,0) / ranked.reduce((n,[,v])=>n+v,0)
  const last = shfSeries(shf.filter(x => x.nivel_geografico === 'estatal')).at(-1)
  const changes = [...new Set(shf.map(municipality).filter(Boolean))].flatMap(name => {
    const series = shfSeries(shf.filter(x => municipality(x) === name))
    const current = series.find(x => x[0] === last?.[0])
    const previous = last && series.find(x => x[0] === (Number(last[0].slice(0, 4)) - 1) + last[0].slice(4))
    return current && previous ? [[name, (current[1] / previous[1] - 1)*100] as [string,number]] : []
  })
  const desc = useData<Row[]>(resource('manova_descriptivos'))
  return <><p className="note">Informe interactivo · evidencia histórica E3</p><div className="bento intelligence"><Panel title="Cómo cambió el índice de vivienda en las dos plazas comparables" note="Variación porcentual frente al mismo trimestre del año anterior. El índice se expresa en puntos y para estimar valores monetarios se requieren comparables de mercado."><div className="finding-values">{changes.map(([name,v])=><div key={name}><span>{name}</span><strong>{format(v,2)}%</strong></div>)}</div><Series data={shfSeries(shf.filter(x=>x.nivel_geografico==='estatal'))} dark={dark} label="Evolución del índice estatal SHF en puntos"/><p>Usa la trayectoria estatal como referencia y revisa comparables recientes en cada municipio.</p><Link to="/mercado">Explorar la serie SHF</Link></Panel>
  <Panel title={`Tres municipios concentran el ${format(score * 100, 1)}% del corte`} note="Cobertura histórica observada de SNIIV. Los trimestres pueden tener meses incompletos."><Series data={first} dark={dark} label="Viviendas registradas en los tres primeros municipios" bars /><p>Prioriza el trabajo de campo en los municipios con más actividad registrada.</p><Link to="/territorio">Ver mapa</Link></Panel>
  <Panel title="El segmento medio pesa más en Manzanillo" note="Muestra multivariada E3. Dos municipios comparables y dependencia temporal. El porcentaje corresponde al promedio de participación en los trimestres analizados."><Waiting {...desc}><div className="finding-values">{(desc.data ?? []).filter(x=>x.proporcion_media_mean != null).map(x=><div key={String(x.municipio)}><span>{String(x.municipio)}</span><strong>{format(Number(x.proporcion_media_mean)*100,1)}%</strong><meter min={0} max={1} value={Number(x.proporcion_media_mean)} aria-label={'Participación media en '+String(x.municipio)}/></div>)}</div></Waiting><p>Compara perfiles de producto antes de decidir qué segmentos estudiar.</p><Link to="/multivariado">Ver análisis multivariado</Link></Panel></div></>
}

export function Downloads() {
  const catalog = useData<{datasets: {nombre:string; fuente:string; filas:number}[]}>(resource('catalogo'))
  const desc: Record<string,string> = {registros_trimestrales:'2010–2026 · municipios con registros SNIIV',indice_shf_colima:'2005–2026 T2 · nivel estatal y dos municipios',comparacion_municipal:'2010–2026 T2 · Manzanillo y Villa de Álvarez'}
  const names:Record<string,string> = {registros_trimestrales:'Actividad habitacional por trimestre',indice_shf_colima:'Evolución del índice de vivienda',comparacion_municipal:'Comparación del mercado municipal'}
  return <><Panel title="Resumen ejecutivo para compartir"><p>Abre el resumen con el corte seleccionado y usa la opción de imprimir o guardar como PDF de tu navegador.</p><Link to="/">Abrir resumen ejecutivo</Link></Panel><Waiting {...catalog}><div className="bento">{catalog.data?.datasets.map(d => <Panel key={d.nombre} title={names[d.nombre] ?? label(d.nombre)} note={desc[d.nombre]}><p>{format(d.filas)} filas · {d.fuente}</p><div className="actions"><a href={`${api}/descargas/${d.nombre}.csv`}><ArrowDownToLine size={16}/> CSV</a></div><details><summary>Formato técnico</summary><a href={`${api}/descargas/${d.nombre}.parquet`}>Descargar Parquet</a></details></Panel>)}</div></Waiting>
  <Panel title="Documentación y condiciones de uso"><div className="actions">{[['Diccionario','diccionario_datos.csv'],['Ficha técnica','datasheet.md'],['Licencia','LICENSE.md'],['Manifiesto SHA256','SHA256SUMS.txt']].map(([n,file]) => <a key={file} href={`${api}/descargas/${file}`}>{n}</a>)}</div></Panel></>
}
