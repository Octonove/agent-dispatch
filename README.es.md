# Agent Dispatch

[![MIT](https://img.shields.io/github/license/Octonove/agent-dispatch)](LICENSE)
[![checks](https://github.com/Octonove/agent-dispatch/actions/workflows/checks.yml/badge.svg)](https://github.com/Octonove/agent-dispatch/actions/workflows/checks.yml)
[English](README.md) · [Instalación](#instalación) · [Leer la skill](es/skills/agent-dispatch-es/SKILL.md) · [Ejemplos](examples/decisions.es.md) · [Pruébala en Invokard](https://invokard.com/es/tools/agent-dispatch)

**¿De verdad necesitas lanzar subagentes?** Agent Dispatch es una skill gratuita para Codex y
Claude Code. Empieza por cero, comprueba qué tareas pueden avanzar en paralelo y delimita
qué puede editar cada agente. Ves el reparto antes de empezar y las comprobaciones al terminar.

> **Pruébala pidiendo solo un plan**
> «Solo plan. Actualiza la web y la herramienta de consola en paralelo. Ambas comparten el mismo
> archivo de bloqueo de dependencias. ¿Quién puede editar qué? No lances nada».

```text
Plan · 2 agentes (un manifiesto cada uno) · la sesión se ocupa del archivo común y ejecuta ambas baterías de pruebas
Éxito · ambas pasan con el mismo archivo · tope de 1 ronda de corrección · 0 agentes lanzados
```

Si cada edición regenera por sí sola el archivo común, toca hacerlas por turnos.
[Mira cómo cambia el reparto al variar una condición](examples/decisions.es.md).

## Instalación

Elige un método por cliente. La skill en español es `agent-dispatch-es` y la
[edición inglesa](skills/agent-dispatch/SKILL.md) es `agent-dispatch`.
Pueden coexistir. Para elegir el idioma con certeza, invoca la que quieras por su nombre.

### Codex

En una conversación de Codex, pide al [instalador de skills](https://developers.openai.com/codex/skills/)
solo la carpeta en español.

```text
$skill-installer install https://github.com/Octonove/agent-dispatch/tree/main/es/skills/agent-dispatch-es
```

Si hace falta, abre otra sesión. Prueba `$agent-dispatch-es Solo plan. ¿Hace falta un agente para repetir una prueba?`
Debería proponer ejecutar el comando en la sesión y dejar el contador de agentes a cero.

¿Prefieres el [catálogo de Codex CLI](https://developers.openai.com/codex/cli/reference/)?
Ejecuta estos comandos en una terminal con soporte de plugins. Para el plugin, usa el nombre completo que muestra el selector de skills.

```sh
codex plugin marketplace add Octonove/agent-dispatch
codex plugin add agent-dispatch-es@agent-dispatch
codex plugin list --marketplace agent-dispatch
```

### Claude Code

Ejecuta estas dos líneas dentro de [Claude Code](https://code.claude.com/docs/en/discover-plugins).

```text
/plugin marketplace add Octonove/agent-dispatch
/plugin install agent-dispatch-es@agent-dispatch
```

Consulta `/skills` en una sesión nueva. Prueba `/agent-dispatch-es:agent-dispatch-es Solo plan. ¿Hace falta un agente para repetir una prueba?`
La [skill independiente](https://code.claude.com/docs/en/skills) del apartado siguiente se invoca con `/agent-dispatch-es`.

### Un solo archivo sin catálogo

Guarda [el SKILL.md en español](https://raw.githubusercontent.com/Octonove/agent-dispatch/main/es/SKILL.md)
en **una** de estas rutas. Crea antes la carpeta de destino. Si el archivo ya existe, revísalo antes de sustituirlo.

| Cliente | Solo este repositorio | Todos tus proyectos |
|---|---|---|
| Codex | `.agents/skills/agent-dispatch-es/SKILL.md` | `~/.agents/skills/agent-dispatch-es/SKILL.md` |
| Claude Code | `.claude/skills/agent-dispatch-es/SKILL.md` | `~/.claude/skills/agent-dispatch-es/SKILL.md` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/agent-dispatch-es/SKILL.md` | `~/.cursor/skills/agent-dispatch-es/SKILL.md` |

En otros clientes compatibles con [Agent Skills](https://agentskills.io/specification), copia la
[carpeta de la skill](es/skills/agent-dispatch-es) al directorio de skills del cliente. Si no
admite skills, pega el texto posterior a la cabecera YAML en las instrucciones del proyecto.

**¿Actualizas una instalación en español?** Antes, las dos ediciones independientes usaban
`agent-dispatch`. Comprueba el idioma antes de mover la copia española a `agent-dispatch-es`
y actualizar el archivo. El identificador del plugin español se mantiene. Su comando pasa a
ser `/agent-dispatch-es:agent-dispatch-es`.

## Cómo decide

| Tipo de tarea | Ejemplo | Modelo y esfuerzo sugeridos |
|---|---|---|
| Comprobable con un comando | Filtrar 40.000 líneas de registro para localizar pruebas fallidas | En la sesión |
| Mecánica con verificación fiable | Aplicar un glosario fijo y conservar los marcadores | Pequeño · bajo |
| Análisis con criterios acordados | Escribir una prueba que detecte el fallo original | Medio · medio |
| Decisión que exige criterio | Elegir cómo redondear o aprobar el resultado | En la sesión |

El modelo y el esfuerzo dependen del [cliente y los perfiles disponibles](examples/decisions.es.md#nombres-de-modelo-por-cliente).
La skill guía al modelo. No concede permisos ni bloquea archivos. Tampoco habilita subagentes ni garantiza
que se active sola. Pide solo un plan para ver el reparto sin ejecutarlo. Al terminar el trabajo,
debe indicar los lanzamientos reales con sus reintentos, las verificaciones y el consumo registrado
o **«sin medir»**. Un recuento de tokens por sí solo no demuestra un ahorro.

## Ejemplo completo — una extensión de Chrome

![Ilustración del reparto de pruebas y traducciones](https://raw.githubusercontent.com/Octonove/agent-dispatch/main/docs/demo.gif)

Una vez fijadas la conversión y las cadenas en inglés, un agente puede escribir pruebas y otros
cuatro preparar un archivo de idioma cada uno. La sesión escribe el código, comprueba una regresión
conocida y revisa las traducciones. Para unas pocas etiquetas, quizá sea más rápido hacerlo todo en la sesión.

[Ver encargos y pruebas de aceptación](examples/chrome-extension.es.md) · [Ver el reparto ilustrado](docs/example-chrome-extension.es.png)

## Contribuir

Ejecuta `python scripts/check.py` con Python 3.9 o posterior y PyYAML. Edita juntos los dos idiomas.
Mantén las descargas individuales `SKILL.md` y `es/SKILL.md` idénticas a sus copias empaquetadas.
La CI también ejecuta `claude plugin validate .` y `claude plugin validate es`. Los
[casos de decisión](examples/decisions.es.md) son pruebas de aceptación manuales. Las comprobaciones estáticas no lanzan agentes.

## Relacionado

- [Invokard](https://invokard.com/es/invokard) — El Orquestador incluye una regla de delegación y selecciona especialistas.
- [CRBRO](https://github.com/Octonove/crbro-memory) — memoria local para comparar resultados entre sesiones.

## Apoya Agent Dispatch

<!-- invokard-coffee -->
**&#9749; Si esto te ahorra tiempo, inv&iacute;tame a un caf&eacute;.** [![Inv&iacute;tame a un caf&eacute; con PayPal](https://img.shields.io/badge/PayPal-Inv%C3%ADtame%20a%20un%20caf%C3%A9-00457C?logo=paypal&logoColor=white)](https://www.paypal.com/donate/?business=stradoxx%40gmail.com&no_recurring=0&currency_code=EUR&item_name=Support%20agent%20dispatch)

O en USDC. Env&iacute;a **solo USDC** y **solo por la red indicada**; por otra red se pierde y no hay forma de recuperarlo.

| Red | Direcci&oacute;n USDC |
|---|---|
| **Solana** | `5n6Gfosk7SdwbvdtE9xiLWpcGPBBBGDZYRfAkWyCk86g` |
| **Ethereum** (ERC-20) | `0xe176866f9d7fdb498e0d4a983d3e34d84dcd6bfc` |

## Licencia

[MIT](LICENSE) · Creada por [Octonove](https://github.com/Octonove).
