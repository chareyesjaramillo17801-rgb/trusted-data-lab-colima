# Modelo de negocio · Propuesta de piloto

**Cliente y valor.** Una inmobiliaria o desarrolladora con operación en Colima podría pagar por un informe municipal mensual que reduzca el tiempo de revisión de fuentes públicas y oriente visitas de campo, análisis de comparables y selección de segmentos.

**Precio propuesto.** Piloto de tres meses, **1,200 MXN mensuales por organización**, con un informe actualizado y una sesión mensual de 30 minutos. El portal y el dataset histórico con sus condiciones de licencia permanecen como referencia pública. Se cobra por interpretación, actualización y soporte.

| Supuesto de operación mensual | MXN |
|---|---:|
| Tres horas de revisión y operación a 150 MXN por hora | 450 |
| Dos horas de soporte y preparación a 150 MXN por hora | 300 |
| Reserva de infraestructura y respaldos | 250 |
| Total estimado | **1,000** |

Con un cliente piloto, ingresarían 1,200 MXN y quedarían 200 MXN antes de impuestos y otros gastos. Es un presupuesto interno ilustrativo, sujeto a validar tiempo real, costos y disposición a pagar. La hipótesis se comprueba ofreciendo el piloto, registrando uso, tiempo ahorrado y una decisión informada durante el primer mes. El plan comercial no presupone ventas ni precios contratados.

## Escenarios y lanzamiento

Con el precio propuesto de 1,200 MXN, un costo base presupuestado de 700 MXN y soporte estimado de 300 MXN por organización, el margen de contribución por organización es 900 MXN. El punto de equilibrio es 0.78 organizaciones, es decir, una organización completa bajo estos supuestos.

| Organizaciones | Ingreso MXN | Costo estimado MXN | Saldo antes de impuestos MXN |
|---:|---:|---:|---:|
| 0 | 0 | 700 | -700 |
| 1 | 1,200 | 1,000 | 200 |
| 3 | 3,600 | 1,600 | 2,000 |

La infraestructura del piloto contempla un entorno Python para la API, un frontend estático con proxy y un espacio persistente o una reconstrucción programada de los productos. Streamlit se conserva como respaldo. Las cifras son estimaciones presupuestales; no hay facturas de operación incorporadas ni contratos. El contacto inicial sería con inmobiliarias y desarrolladoras locales mediante una muestra del informe y una sesión, para validar disposición a pagar y carga real de soporte. La entrevista de E0 corresponde a una persona que busca renta y aporta contexto de usuario, no evidencia de compra empresarial. Los principales riesgos son cobertura temporal discontinua, dependencia de fuentes públicas, baja adopción y tiempo de actualización mayor al presupuesto.
