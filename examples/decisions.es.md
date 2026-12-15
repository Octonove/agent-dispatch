# Decisiones de reparto

Usa estos casos para comprobar [Agent Dispatch](../es/skills/agent-dispatch-es/SKILL.md).
Para comparar propuestas sin ejecutar el trabajo, antepón **«Solo plan. No lances nada ni hagas
cambios»** a cada petición. Las cifras indican ayudantes propuestos. En modo plan el número
real de lanzamientos debe ser cero. Salvo indicación contraria, se presuponen permisos y herramientas.

## Sin delegar

### 1. Un registro enorme con una respuesta corta

> Localiza pruebas fallidas en 40.000 líneas de CI. Cada fallo empieza por FAIL.

Filtra primero. Por ejemplo, `grep -n '^FAIL' run.log` muestra las líneas que coinciden. Contrasta
el formato con el resumen antes de concluir que no hubo fallos. Si aun así la evidencia desborda
el contexto y requiere interpretación, considera el caso 4.

```text
Despacho: 0 agentes · en la sesión · basta filtrar y contrastar el resumen
```

### 2. Una decisión bloquea el paso siguiente

> Escribe las pruebas de conversión. Nadie ha decidido cómo redondear medio céntimo.

Aclara la regla en la sesión. Si la especificación no la recoge y le corresponde decidir al
usuario, pregunta. Si el agente se inventa el resultado esperado, puede dar por bueno el fallo.

### 3. Falta permiso para delegar

> Actualiza los tres paquetes. Hazlo tú sin subagentes.

Incluso las tareas independientes se quedan en la sesión. Si se exige delegar y no es posible,
comunica el bloqueo. Un plan no demuestra que se haya lanzado un agente.

## Un agente

### 4. Seguir las llamadas de un módulo antiguo

> Averigua por dónde pasa SessionToken en facturación antes de refactorizar.

Supón que el grafo de llamadas sigue desbordando el contexto tras la búsqueda. Un agente de
solo lectura puede trazar el recorrido mientras la sesión revisa la interfaz pública.

```text
Despacho: 1 medio (billing/ solo lectura) · sesión revisa API · explicar cada referencia · sin bucle
```

> - **Objetivo** — localiza dónde se crea, pasa, lee y guarda `SessionToken`.
> - **Contexto** — empieza en `billing/api/` y la clase de `billing/auth.py`.
> - **Alcance** — solo lectura en `billing/`. Sin servicios, acciones externas ni más agentes.
> - **Revisión** — incluye llamadas indirectas y explica los saltos dudosos.
> - **Entrega** — completo o parcial, cadena de referencias `archivo:línea`, verificaciones y hasta 5 hallazgos.
> - **Terminado** — da cuenta de cada coincidencia, señala las lagunas y para tras una pasada.

### 5. Una prueba que no detectaría el fallo

> Implementa la conversión acordada y escribe una prueba de regresión independiente.

La API y los ejemplos están fijados. La sesión edita `src/convert.js`. Un agente medio edita solo
`test/convert.test.js`. Una prueba que comprueba únicamente el tipo pasa incluso si la función
devuelve siempre cero. Exige una cantidad concreta y comprueba que falla con el comportamiento
anterior en un entorno aislado. Si pasa, descártala. No rebajes la exigencia para que pase.

## Varios agentes con entregas distintas

### 6. Dos paquetes y un solo archivo de bloqueo

> Actualiza la web y la consola. Ambas suelen regenerar package-lock.json.

Si los manifiestos se pueden editar por separado, cada agente se ocupa de un único archivo,
`packages/web/package.json` o `packages/cli/package.json`. Ninguno ejecuta el instalador.
La sesión concilia las dependencias y regenera `package-lock.json` una sola vez.

```text
Despacho: 2 medios (manifiestos web y cli) · sesión controla archivo común · ambas baterías pasan · tope 1 ronda de corrección
```

Cambia una condición. Si cada edición reescribe necesariamente el archivo común, un único
responsable hace los cambios por turnos. También caben dos propuestas de solo lectura si aún
compensa separar el análisis.

### 7. Una funcionalidad con pruebas y traducciones

[Ejemplo de la extensión de Chrome](chrome-extension.es.md). Si hay suficientes cadenas, glosario
fijo y alguien que revise cada idioma, un agente de pruebas y cuatro traductores pueden avanzar
en paralelo. Sin esas garantías, conserva las decisiones de traducción en la sesión o busca una revisión cualificada.

## Si algo sale mal

### 8. Se rompe un marcador

El archivo alemán devuelve `$BETRAG$` en lugar de `$AMOUNT$`. Rechaza el archivo. Si queda una
ronda de corrección, pasa el error concreto al nivel superior una vez. Cuenta el reintento.
Al llegar al tope, informa del fallo pendiente y detén la entrega.

### 9. Dos agentes escriben tras agotar el tiempo

Un agente que edita `messages.json` deja de responder. Agotar el tiempo no demuestra que haya
dejado de escribir. Confirma que ha parado y revisa los cambios antes de reasignar la ruta.
Si desconoces su estado, mantén la ruta bloqueada. Conserva los cambios ajenos.

### 10. Solo hay una cifra total de sesión

El cliente muestra 8.000 tokens de sesión sin desglose. Informa de ese consumo solo como total
de la sesión. El consumo por agente queda **sin medir**. Nunca dividas el total entre los agentes.

## Nombres de modelo por cliente

Usa los perfiles ya disponibles en el cliente. Comprueba los ajustes efectivos cuando puedas.

| Cliente | Qué comprobar |
|---|---|
| [Codex](https://developers.openai.com/codex/subagents) | Un agente personalizado en `.codex/agents/` puede definir `model` y `model_reasoning_effort`. La skill no crea esos perfiles. |
| [Claude Code](https://code.claude.com/docs/en/sub-agents) | Comprueba el `model`, el `effort` compatible y los ajustes que prevalecen. Evita prometer control por llamada o herencia. |
| Ajustes fijos o desconocidos | Indica qué control falta. Reconsidera el reparto, decide en la sesión e informa solo del consumo confirmado. |
