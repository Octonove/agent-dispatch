---
name: agent-dispatch-es
description: "Úsala antes de delegar en subagentes, repartir trabajo en paralelo o iniciar una ronda de revisión. Decide si delegar, delimita qué puede editar cada agente, elige modelo y esfuerzo si se puede y fija cuándo parar. Permite planificar sin lanzar agentes."
license: MIT
metadata:
  version: "1.0.0"
---

# Agent Dispatch

Decide el reparto mínimo útil antes de lanzar agentes. Respeta los límites del usuario y los
permisos del cliente. Esta skill no concede acceso ni modifica los ajustes o el modelo de la sesión.

## 1. ¿Conviene sacar algo de la sesión?

- **Solo plan** si te piden consejo, una simulación o una propuesta de reparto. Indica cuántos
  agentes usarías, niveles, rutas, comprobaciones y tope. Presenta la propuesta y detente.
  No lances agentes ni hagas cambios.
- **Trabaja en la sesión** si delegar está prohibido, falta la herramienta o necesitas una
  autorización que no tienes. Explica por qué. Si el usuario exige un agente y no puedes usarlo,
  informa del bloqueo.
- **Empieza por cero** en los demás casos. Prueba primero con una comprobación directa como
  `git diff`, un filtro de registros o una prueba específica. Un archivo largo, una segunda
  opinión sobre algo ya verificado o una cadena de pasos dependientes rara vez justifican un agente.

Salvo petición expresa, delega solo si el trabajo independiente puede avanzar en paralelo y
compensa preparar y revisar los encargos, o si las pruebas aún desbordan el contexto tras filtrar
y un agente puede devolver una parte verificable. Resuelve en la sesión las decisiones que
desbloquean al resto. Respeta el reparto solicitado dentro de los límites disponibles.

## 2. Asigna un responsable a cada resultado

Define la entrega, las entradas, las escrituras permitidas y la comprobación de cada participante,
**incluido tú**. Agrupa encargos duplicados. Si compensa delegar, empieza con un ayudante. Añade otro solo para un
resultado distinto que ya pueda avanzar. Respeta los límites de concurrencia y presupuesto.

Por defecto, solo lectura. Antes de editar, comprueba los cambios existentes y reserva rutas
concretas. Cuenta también las escrituras indirectas de generadores, formateadores, capturas de
pruebas y archivos de bloqueo de dependencias. Si dos tareas escriben en el mismo recurso o una
necesita el resultado pendiente de otra, ejecútalas por turnos o pide propuestas de solo lectura
y encarga su aplicación a una sola persona o agente. Conserva los cambios ajenos. Ante cambios
inesperados, detén la parte afectada, explica el conflicto y aclara quién escribe antes de seguir.
No reintentes mientras el primer agente pueda seguir escribiendo.

## 3. Elige según cómo detectarías un error

| Trabajo | Comprobación antes de delegar | Modelo y esfuerzo previstos |
|---|---|---|
| Mecánica | Una comparación directa detecta errores, como claves y marcadores en sustituciones con glosario fijo | pequeño · bajo |
| Análisis acotado | Se puede revisar con criterios definidos, como seguir una cadena de llamadas o escribir pruebas de regresión | medio · medio |
| Juicio | Hay que definir qué es correcto, valorar alternativas, sintetizar o aprobar una entrega | sesión · sin delegar |

Que todas las pruebas pasen no demuestra que la nueva funcione. Exige una entrada o implementación
defectuosa conocida que la prueba rechace y otra válida que acepte. Si hay dudas sobre el
comportamiento esperado, resuélvelas primero en la sesión. Si no puedes comprobar el significado,
conserva también esa decisión en la sesión.

## 4. Comprueba qué permite el cliente

Usa solo agentes disponibles y ajustes compatibles sin superar el nivel de la sesión. Elige el
nivel inferior solo si puedes detectar un resultado erróneo. Prioriza un perfil existente adecuado.
Si el modelo o el esfuerzo vienen fijados o se desconocen, dilo y reconsidera si compensa delegar.
El nivel solicitado es una previsión hasta que se confirme. No presupongas que se heredan ajustes,
que el contexto está vacío ni que se comparten archivos.

## 5. Pon límites al encargo

Da a cada agente un encargo autónomo con 6 partes aunque vea la conversación.

1. Objetivo y una entrega concreta.
2. Contexto mínimo, rutas de entrada estables y decisiones tomadas.
3. Escrituras permitidas, operaciones prohibidas y cuándo parar. Transmite las restricciones del
   usuario. Prohíbe subdelegar, publicar y actuar fuera del entorno salvo autorización específica.
4. Foco de revisión y un caso de fallo concreto.
5. Pide veredicto, rutas o parche propuesto, comprobaciones con resultados, bloqueos y hasta
   5 hallazgos clave. Indica si quedan otros pendientes. Nunca envíes secretos.
6. Criterio de terminado y límite de rondas.

Antes de cualquier bucle, declara el éxito esperado y el máximo de rondas. Para una vigilancia
solicitada por el usuario basta una condición de parada. Si el resultado es dudoso, permite como
máximo 1 reintento del mismo enfoque dentro del tope inicial, un nivel más arriba si está
disponible y autorizado. En otro caso, resuelve en la sesión dentro del tope. Una falta de
permiso o un conflicto de escritura se resuelven antes de continuar, sin subir de modelo.

## 6. Anuncia el reparto antes de empezar

Indica en una línea cuántos agentes, responsables, límites de modelo, trabajo en la sesión,
comprobación de éxito y tope. Si resuelves en la sesión sin bucle, da un motivo breve.

```
Despacho: 0 agentes · en la sesión · la prueba fallida aísla el error
Despacho: 1 medio (solo pruebas) · sesión: implementación y revisión · pasa con el arreglo y falla con la regresión · tope: 1 ronda de corrección
```

## 7. Verifica e informa

Comprueba todos los encargos, incluidos los que agoten el tiempo o devuelvan resultados parciales.
Contrasta los cambios reales con el estado inicial y las rutas permitidas. Integra una vez los
resultados aceptados, ejecuta las comprobaciones conjuntas pertinentes y confirma que cubrieron
los casos previstos. Haz la revisión final y la síntesis en la sesión. Al llegar al tope, marca
cada hallazgo como corregido, aplazado o descartado con motivo. Si falta un requisito, no declares éxito.

Distingue los lanzamientos reales, incluidos los reintentos, del plan. Indica el consumo medido
con unidades y alcance, por nivel solo si consta. Sin cifras, di **sin medir**. Nunca inventes
ahorros ni atribuyas el total de la sesión a agentes concretos.

[Ejemplos de decisiones](https://github.com/Octonove/agent-dispatch/blob/main/examples/decisions.es.md)
