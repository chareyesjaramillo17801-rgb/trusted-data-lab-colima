import { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, NavLink, Route, Routes, useLocation } from 'react-router-dom'
import { Activity, BarChart3, BookOpen, Building2, ChartNoAxesCombined, Download, House, Layers3, Map, Menu, Moon, Radar, ScanLine, ShieldCheck, Sun } from 'lucide-react'
import { cutResource, readableDate, resource, repo, useData, type Cut, type Row } from './data'
import { Downloads, Evidence, EvidenceText, Findings, Forecast, Home, Market, ModelEvidence, Monitor, Quality, Territory } from './pages'
import { Comparador, Fuentes } from './comercial'
import { Tecnico } from './tecnico'
import { Panel, Waiting } from './visual'
import 'leaflet/dist/leaflet.css'
import './styles.css'

const groups = [
  { name: 'Mercado de Colima', pages: [['/', 'Resumen ejecutivo', House], ['/mercado', 'Panorama del mercado', ChartNoAxesCombined], ['/territorio', 'Explorador de zonas', Map], ['/comparador','Comparador de municipios',BarChart3]] },
  { name: 'Decisiones comerciales', pages: [['/pronosticos', 'Perspectivas del mercado', Activity], ['/hallazgos', 'Inteligencia comercial', Radar], ['/descargas', 'Reportes y datos', Download], ['/fuentes', 'Fuentes y metodología', BookOpen], ['/acerca', 'Acerca del observatorio', Building2]] },
  { name: 'Evidencia académica', pages: [['/tecnico','Centro técnico',House], ['/estadistica', 'Análisis estadístico', BarChart3], ['/multivariado', 'Análisis multivariado', Layers3], ['/modelos','Evaluación de pronósticos', Activity], ['/monitor', 'Monitor del pipeline', ScanLine], ['/calidad', 'Centro de calidad', ShieldCheck], ['/auditoria', 'Auditoría y transparencia', BookOpen]] },
] as const

function App() {
  const [dark, setDark] = useState(() => localStorage.getItem('tdl-theme') === 'dark')
  const [collapsed, setCollapsed] = useState(() => window.innerWidth < 900)
  const { pathname } = useLocation()
  const technical = groups[2].pages.some(([path])=>path === pathname)
  const [cut, setCut] = useState<Cut>('historico')
  const title = groups.flatMap(g => [...g.pages]).find(([path]) => path === pathname)?.[1] ?? 'Página no encontrada'
  const [poll, setPoll] = useState(0)
  useEffect(() => {
    if (cut !== 'operativo') return
    const timer = setInterval(() => setPoll(value => value + 1), 30000)
    return () => clearInterval(timer)
  }, [cut])
  const registrations = useData<Row[]>(cutResource('registros', cut), poll)
  const shf = useData<Row[]>(cutResource('shf', cut), poll)
  const historicalShf = useData<Row[]>(pathname === '/pronosticos' ? resource('shf') : '')
  const props = { registrations: registrations.data ?? [], shf: shf.data ?? [], dark, cut }
  const processing = useData<{procesamiento:Row}>('/monitor', poll)
  useEffect(() => {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light'
    localStorage.setItem('tdl-theme', dark ? 'dark' : 'light')
  }, [dark])
  useEffect(() => { window.scrollTo(0, 0) }, [pathname])
  const marketView = (node: React.ReactNode) => <Waiting data={registrations.data && shf.data} error={registrations.error ?? shf.error}>{node}</Waiting>
  return <div className={collapsed ? 'shell collapsed' : 'shell'}>
    <aside id="menu-principal" className="sidebar">
      <NavLink to="/" className="brand" aria-label="TDL Habitat"><span><Building2 size={22}/></span><div><strong>TDL HABITAT</strong><small>Trusted Data Lab · Colima</small></div></NavLink>
      <nav aria-label="Secciones">{(technical ? groups.slice(2) : groups.slice(0,2)).map(group => <div className="nav-group" key={group.name}><h2>{group.name}</h2>{group.pages.map(([path, name, Icon]) => <NavLink key={path} to={path} end={path === '/'} onClick={() => { if (innerWidth < 900) setCollapsed(true) }}><Icon size={17}/>{name}</NavLink>)}</div>)}</nav>
      <div className="side-bottom"><NavLink className="space-switch" to={technical ? '/' : '/tecnico'}><BookOpen size={17}/> {technical ? 'Volver al portal comercial' : 'Abrir centro técnico'}</NavLink><button onClick={() => setDark(!dark)}>{dark ? <Sun size={17}/> : <Moon size={17}/>} {dark ? 'Modo claro' : 'Modo oscuro'}</button></div>
    </aside>
    <div className="body">
      <header className="top"><button title="Alternar menú" aria-label="Alternar menú" aria-controls="menu-principal" aria-expanded={!collapsed} onClick={() => setCollapsed(!collapsed)}><Menu size={23}/></button><strong>{title}</strong>{['/','/mercado','/territorio','/comparador','/fuentes'].includes(pathname) && <label className="edition">Periodo de referencia <select value={cut} onChange={e=>setCut(e.target.value as Cut)}><option value="historico">Corte histórico E3</option><option value="operativo">Último procesamiento disponible</option></select></label>}</header>
      <main id="contenido">
        {pathname !== '/' && pathname !== '/tecnico' && <div className="section-title"><h1>{title}</h1><p>{technical ? 'Trusted Data Lab · Evidencia técnica' : cut === 'operativo' && ['/mercado','/territorio','/comparador','/fuentes'].includes(pathname) ? 'Procesado el ' + readableDate(processing.data?.procesamiento.ejecutado_utc) : 'Observatorio Inmobiliario de Colima'}</p></div>}
        <Routes>
          <Route path="/" element={marketView(<Home {...props}/>)}/>
          <Route path="/mercado" element={marketView(<Market {...props}/>)}/>
          <Route path="/territorio" element={marketView(<Territory {...props}/>)}/>
          <Route path="/comparador" element={marketView(<Comparador {...props}/>)}/>
          <Route path="/pronosticos" element={<Waiting {...historicalShf}><Forecast shf={historicalShf.data ?? []} dark={dark}/></Waiting>}/>
          <Route path="/modelos" element={<ModelEvidence />}/>
          <Route path="/fuentes" element={<Fuentes cut={cut} processing={processing.data?.procesamiento.ejecutado_utc}/>}/>
          <Route path="/tecnico" element={<Tecnico dark={dark}/>}/>
          <Route path="/estadistica" element={<Evidence key="e2" group="estadistica-e2" dark={dark}/>}/>
          <Route path="/multivariado" element={<Evidence key="e3" group="estadistica-e3" dark={dark}/>}/>
          <Route path="/hallazgos" element={<FixedFindings dark={dark}/>}/>
          <Route path="/monitor" element={<Monitor />}/>
          <Route path="/calidad" element={<Quality />}/>
          <Route path="/auditoria" element={<><Panel title="Resumen de transparencia"><p>La auditoría E3 registró nueve hallazgos, sin hallazgos críticos abiertos en la evaluación recibida. La disponibilidad temporal y la reproducción independiente siguen pendientes.</p><p>El Sello TDL está solicitado.</p></Panel><details className="evidence-disclosure"><summary>Respuesta completa a la auditoría</summary><EvidenceText title="Respuesta a la auditoría E3" id="auditoria"/></details><details className="evidence-disclosure"><summary>Solicitud y criterios del Sello TDL</summary><EvidenceText title="Solicitud del Sello TDL" id="sello"/></details></>}/>
          <Route path="/descargas" element={<Downloads/>}/>
          <Route path="/acerca" element={<div className="bento"><Panel title="Inteligencia territorial para el mercado de vivienda"><p>TDL Habitat reúne registros SNIIV, índices SHF y límites INEGI para comparar municipios, identificar trayectorias y priorizar estudios de mercado en Colima.</p><p>Christian Aylen Reyes Jaramillo · Tecnológico Nacional de México, Campus Colima.</p></Panel><Panel title="Alcance y uso responsable"><p>La unidad de análisis es municipal o estatal. Los registros institucionales describen actividad observada y el índice SHF mide evolución en puntos. Para estimar precios individuales, disponibilidad o rentabilidad se necesitan fuentes adicionales.</p><a href={repo}>Código, metodología y fuentes</a></Panel></div>}/>
          <Route path="*" element={<Panel title="Página no encontrada"><NavLink to="/">Volver al inicio</NavLink></Panel>}/>
        </Routes>
      </main>
    </div>
  </div>
}

function FixedFindings({dark}:{dark:boolean}) {
  const registrations = useData<Row[]>(resource('registros'))
  const shf = useData<Row[]>(resource('shf'))
  return <Waiting data={registrations.data && shf.data} error={registrations.error ?? shf.error}><Findings registrations={registrations.data ?? []} shf={shf.data ?? []} dark={dark}/></Waiting>
}

createRoot(document.getElementById('root')!).render(<BrowserRouter><App/></BrowserRouter>)
