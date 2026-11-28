# Solicitud de evaluacion del Sello TDL

Proyecto: Observatorio inmobiliario de Colima.
Modalidad: individual.
Entrega: E3.
Fecha de preparacion: 28 de noviembre de 2026.

## Objetivo

Solicitar la evaluacion del observatorio conforme
a los criterios de calidad establecidos en el
proyecto TRUSTED DATA LAB.

## Matriz de cumplimiento

| Criterio | Umbral | Evidencia disponible | Estado |
|---|---|---|---|
| Disponibilidad | 95% | 92.86% de ejecuciones programadas exitosas en la ventana evaluada | No acreditado |
| Completitud Oro | 95% | 100% de campos aplicables en los tres datasets publicados localmente | Evidencia local |
| Cobertura de pruebas | 60% | 68.07% en Windows y Docker Linux con 55 pruebas aprobadas | Evidencia local |
| Secretos expuestos | 0 | Gitleaks 8.30.1: cero detecciones en 86 commits y copia candidata | Evidencia local |
| Hallazgos criticos abiertos | 0 | Auditoria cruzada recibida sin hallazgos criticos | Acreditado para la auditoria recibida |
| Reproducibilidad | Clon independiente | Reproduccion exacta de 772 registros en Windows y Docker Linux | Pendiente clon independiente |

## Evidencias

- [Cobertura](COBERTURA.md)
- [Seguridad](SEGURIDAD_E3.md)
- [Auditoria](RESPUESTA_AUDITORIA.md)
- [Captura](DIAGNOSTICO_CAPTURA.md)
- [Datasheet](../datasheet.md)
- [Optimizacion](../optimizacion.md)
- [Datasets](../../../data/publicacion/e3/)

## Acciones pendientes

- Verificar los workflows en GitHub Actions.
- Comprobar la reproduccion desde un clon limpio.
- Confirmar la cobertura mediante CI remoto.
- Continuar el seguimiento de disponibilidad.

## Declaracion

Se solicita la evaluacion del proyecto con las
evidencias disponibles. No se afirma que el
Sello TDL haya sido otorgado ni que todos
los criterios esten acreditados.
