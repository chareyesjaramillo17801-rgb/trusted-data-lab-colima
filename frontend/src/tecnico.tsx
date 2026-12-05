import { Activity, ArrowDown, ArrowLeft, ArrowRight, BarChart3, BookOpen, Database, Fingerprint, GitBranch, Layers3, ScanLine, ShieldCheck, Workflow } from 'lucide-react'
import { Link } from 'react-router-dom'
import { format, readableDate, repo, resource, useData, type Row } from './data'
import { Chart, Panel, Waiting } from './visual'
import './tecnico.css'

type Monitor = {consulta:Row; captura:Row; procesamiento:Row; cuarentena:Record<string,Record<string,number>>; captura_pendiente_de_procesar:boolean}
type Period = {periodo:string;meses_observados:number}
type Benchmark = {resultados:{antes:{tiempo_promedio_s:number};despues:{tiempo_promedio_s:number}};reduccion_porcentual:{tiempo_promedio_s:number}}
type RequestState = {data?:unknown;error?:string}
const nodes = [
  ['Fuentes institucionales','SNIIV y SHF aportan indicadores. INEGI aporta los límites municipales.','/fuentes',Database,'fuentes'],
  ['Captura','El extractor registra la consulta SNIIV y reutiliza el archivo cuando el contenido coincide.','/monitor',ScanLine,'fuentes'],
  ['Bronce','Conserva las respuestas institucionales y sus metadatos.','/monitor',Database,'bronce'],
  ['Puerta de calidad','Valida el esquema y separa los registros rechazados.','/calidad',ShieldCheck,'calidad'],
  ['Plata','Conserva registros válidos y normalizados por fuente.','/monitor',Layers3,'plata'],
  ['Oro','Agrupa la actividad trimestral y construye la comparación municipal.','/monitor',Layers3,'oro'],
  ['FastAPI','Sirve productos y evidencias de solo lectura a React.','/monitor',Workflow,'api'],
  ['React','Presenta el corte histórico y los productos operativos disponibles.','/',BarChart3,'api'],
] as const
const modules = [
  ['/monitor','Monitor del pipeline','Consulta, captura, procesamiento y cuarentena.','Operación',Activity],
  ['/calidad','Centro de calidad','Métricas históricas, metodología y criterios del Sello TDL.','Confiabilidad',ShieldCheck],
  ['/estadistica','Análisis estadístico','Diseño experimental, diagnósticos y optimización.','Análisis',BarChart3],
  ['/multivariado','Análisis multivariado','PCA, MANOVA y perfiles municipales.','Análisis',Layers3],
  ['/modelos','Evaluación de pronósticos','Comparación de modelos, errores y supuestos.','Métodos',Activity],
  ['/auditoria','Auditoría y transparencia','Hallazgos, respuestas y evidencia original.','Transparencia',Fingerprint],
  ['/descargas','Documentación y reproducibilidad','Accede a los productos originales, ficha técnica y manifiesto SHA256.','Recursos',BookOpen],
] as const
const timeline = [
  ['E0','Fundamentos','Pregunta inmobiliaria, diagnóstico inicial y fuentes institucionales.','Evidencia histórica'],
  ['E1','Datos de confianza','Validación, cuarentena y pronósticos exploratorios.','Evidencia histórica'],
  ['E2','Territorio y experimentación','Cartografía INEGI, auditoría y diseño factorial.','Evidencia histórica'],
  ['E3','Publicación y análisis','Publicación reproducible, optimización, PCA y MANOVA.','Tag e3'],
  ['E4','Demostración y cierre','Portal React y flujo técnico ensayado. Entregables académicos y publicación en revisión.','En cierre'],
] as const

function metric(value:number|undefined, request:RequestState, unit:string) {
  if (request.error) return 'No disponible'
  if (request.data === undefined) return 'Cargando…'
  return value === undefined ? 'Sin evidencia' : format(value,2)+unit
}

export function Tecnico({dark}:{dark:boolean}) {
  const complete = useData<{completitud_bruta_pct:number;completitud_aplicable_pct:number}>(resource('completitud'))
  const coverage = useData<{totals:{percent_covered:number}}>(resource('cobertura'))
  const pca = useData<{varianza_pc1_pc2_pct:number}>(resource('resumen_pca'))
  const variance = useData<Row[]>(resource('pca_varianza'))
  const benchmark = useData<Benchmark>(resource('rendimiento'))
  const monitor = useData<Monitor>('/monitor')
  const periods = useData<Period[]>('/cobertura-temporal?corte=operativo')
  const current = monitor.data
  const latest = periods.data?.at(-1)
  const proc = current?.procesamiento ?? {}
  const metrics = [
    ['Completitud de celdas aplicables',metric(complete.data?.completitud_aplicable_pct,complete,'%'),'E3 · evaluación del 29 nov. 2026','/calidad',ShieldCheck],
    ['Cobertura de código',metric(coverage.data?.totals.percent_covered,coverage,'%'),'E3 · informe archivado de cobertura','/calidad',ScanLine],
    ['Varianza explicada por PC1 y PC2',metric(pca.data?.varianza_pc1_pc2_pct,pca,'%'),'E3 · muestra multivariada fija','/multivariado',Layers3],
    ['Reducción del tiempo medio',metric(benchmark.data?.reduccion_porcentual.tiempo_promedio_s,benchmark,'%'),'E3 · benchmark alternado, diez ejecuciones por versión','/estadistica',Activity],
  ] as const
  return <div className="technical-home">
    <header className="hero tech-hero">
      <svg className="tech-illustration" viewBox="0 0 520 350" aria-hidden="true" focusable="false">
        <g fill="none" stroke="#79dece" strokeWidth="2"><path d="M32 175H116L181 87H275L340 175H487M116 175l65 88h94l65-88M181 87v176m94-176v176M340 175l62-87h58m-120 87 62 88h58"/><circle cx="250" cy="175" r="145" strokeDasharray="3 8"/></g>
        <g fill="#123a47" stroke="#89ead8" strokeWidth="2">{[[32,175],[116,175],[181,87],[181,263],[275,87],[275,263],[340,175],[402,88],[402,263],[460,88],[460,263],[487,175]].map(([x,y])=><circle cx={x} cy={y} r={x===340?13:7} key={`${x}-${y}`}/>)}</g>
      </svg>
      <div className="hero-content"><p className="eyebrow">CENTRO TÉCNICO · TRUSTED DATA LAB</p><h1>La inteligencia detrás de los datos.</h1><p>Consulta cómo se capturan y transforman los datos, qué controles superan y qué evidencia estadística respalda los resultados de TDL Habitat.</p><div className="actions"><Link className="primary" to="/monitor">Monitor del pipeline <ArrowRight size={16}/></Link><Link to="/calidad">Centro de calidad</Link><a href="#evidencias-tecnicas">Evidencias del proyecto</a></div></div>
    </header>
    <div className="metrics tech-metrics" aria-label="Indicadores históricos E3">{metrics.map(([title,value,note,url,Icon])=><Link to={url} className="metric tech-metric" key={title}><Icon size={21}/><span>{title}</span><strong>{value}</strong><small>{note}</small><span className="tech-link">Ver evidencia <ArrowRight size={14}/></span></Link>)}</div>
    <div className="tech-layout">
      <section className="panel" id="arquitectura-tecnica"><h2>Arquitectura del observatorio</h2><p className="note">Flujo de datos y rutas de consulta.</p>
        <ol className="tech-flow">{nodes.map(([title,copy,url,Icon,layer], i)=>{
          const Connector = i < 3 ? ArrowRight : i === 3 ? ArrowDown : ArrowLeft
          return <li key={title} data-layer={layer}>
            <Link className="tech-node" to={url}><Icon size={19}/><span><b>{i+1}. {title}</b><small>{copy}</small></span></Link>
            {i < nodes.length-1 && <><Connector className="tech-edge tech-edge-desktop" size={18} aria-hidden="true"/><ArrowDown className="tech-edge tech-edge-mobile" size={16} aria-hidden="true"/></>}
            {title==='Puerta de calidad'&&<Link className="tech-branch" to="/monitor"><GitBranch size={16}/> Cuarentena · rechazos y motivos</Link>}
            {title==='Oro'&&<div className="tech-branch"><GitBranch size={16}/> Streamlit · respaldo independiente con lectura de productos locales</div>}
          </li>
        })}</ol>
      </section>
      <section className="panel" id="estado-tecnico"><h2>Estado operativo</h2><p className="note">Última evidencia del clon conectado.</p><Waiting {...monitor}>{current&&<><dl className="tech-status">
        <div><dt>Última consulta</dt><dd>{readableDate(current.consulta.captured_at_utc)}<small>{String(current.consulta.estado_captura ?? 'Sin estado documentado').replaceAll('_',' ')}</small></dd></div>
        <div><dt>Última captura con archivo</dt><dd>{readableDate(current.captura.captured_at_utc)}</dd></div>
        <div><dt>Último procesamiento</dt><dd>{readableDate(proc.ejecutado_utc)}</dd></div>
        <div><dt>Último trimestre SNIIV</dt><dd>{latest ? `${latest.periodo} · ${latest.meses_observados}/3 meses observados` : periods.error ? 'No disponible' : 'Cargando…'}</dd></div>
        <div><dt>Validación de la consulta</dt><dd>{String(current.consulta.validacion ?? 'Sin evidencia')}</dd></div>
        {['sniiv','shf'].map(source=><div key={source}><dt>{source.toUpperCase()} · puerta de calidad</dt><dd>{proc[source+'_validos'] == null ? 'Sin evidencia' : `${format(Number(proc[source+'_validos']))} válidos · ${proc[source+'_rechazados'] ?? '—'} rechazados`}</dd></div>)}
        <div><dt>Cuarentena</dt><dd>{Object.keys(current.cuarentena).length ? Object.values(current.cuarentena).some(x=>Object.keys(x).length) ? 'Motivos disponibles en el monitor' : 'Productos disponibles, sin motivos registrados' : 'Sin productos legibles'}</dd></div>
      </dl>{current.captura_pendiente_de_procesar&&<p className="empty">La captura guardada aún no corresponde al procesamiento mostrado.</p>}</>}</Waiting><Link className="inline" to="/monitor">Abrir monitor <ArrowRight size={16}/></Link></section>
    </div>
    <section id="graficas-tecnicas" aria-label="Visualizaciones técnicas" className="bento">
      <Panel title="Tiempo medio del pipeline" note="Benchmark alternado E3 · segundos · 10 ejecuciones por versión."><Waiting {...benchmark}>{benchmark.data&&<Chart dark={dark} label="Tiempo medio antes y después en segundos" option={{color:['#0d9488'],xAxis:{type:'category',data:['Antes','Optimizado']},yAxis:{type:'value',name:'segundos'},series:[{type:'bar',data:[benchmark.data.resultados.antes.tiempo_promedio_s,benchmark.data.resultados.despues.tiempo_promedio_s],label:{show:true,position:'top',formatter:({value}:{value:number})=>format(value,2)+' s'}}]}}/>}</Waiting><Link to="/estadistica">Ver benchmark y metodología</Link></Panel>
      <Panel title="Varianza explicada acumulada por componente" note="PCA E3 · porcentaje acumulado · muestra fija."><Waiting {...variance}>{variance.data&&<Chart dark={dark} label="Varianza acumulada por componente principal" option={{color:[dark?'#38bdf8':'#2563eb'],xAxis:{type:'category',data:variance.data.map(x=>x.componente)},yAxis:{type:'value',max:100,name:'%'},series:[{type:'line',areaStyle:{opacity:.12},data:variance.data.map(x=>x.varianza_acumulada_pct)}]}}/>}</Waiting><Link to="/multivariado">Consultar PCA y MANOVA</Link></Panel>
    </section>
    <section className="tech-modules" aria-label="Módulos técnicos">{modules.map(([to,title,copy,tag,Icon])=><Link className="panel tech-module" key={to} to={to}><Icon size={23}/><small>{tag}</small><h2>{title}</h2><p>{copy}</p><ArrowRight size={18}/></Link>)}</section>
    <section className="panel" id="evidencias-tecnicas"><h2>Evolución del observatorio</h2><ol className="tech-timeline">{timeline.map(([stage,title,copy,state])=><li key={stage}><b>{stage}</b><small>{state}</small><h3>{title}</h3><p>{copy}</p>{stage==='E4'?<Link to="/monitor">Ver evidencia operativa</Link>:<a href={`${repo}/tree/e3/docs/${stage}`}>Ver documentación</a>}</li>)}</ol></section>
  </div>
}
