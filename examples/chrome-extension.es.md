# Una extensión de Chrome con cinco entregas independientes

> Resalta precios y conviértelos a euros. Añade selector de moneda, pruebas de conversión
> y traducciones del inglés al español, francés, alemán e italiano.

Es un plan ilustrativo. Suponemos un catálogo amplio de frases fijas, glosario aprobado,
modelos disponibles y permiso para delegar. Para diez etiquetas, la sesión podría acabar
antes de que los ayudantes recibieran el encargo.

![Reparto ilustrado](../docs/example-chrome-extension.es.png)

## Primero, fija las entradas

La sesión decide la interfaz, implementa la extensión y prepara el catálogo inglés.
En este ejemplo, la especificación define un importe numérico, un tipo de cambio en euros por
unidad de origen y un resultado redondeado a céntimos. Para la prueba usamos 0,80 EUR por USD.
Una moneda desconocida provoca una excepción. Todos leen entradas estables. La sesión revisa
los cambios existentes antes de asignar rutas.

## Declara el reparto

```text
Despacho: 1 medio (pruebas de conversión) + 4 pequeños (un idioma cada uno) · sesión controla código y revisión · regresión detectada, catálogos coherentes · tope 1 ronda de corrección
```

| Responsable | Único archivo que puede escribir | Esfuerzo previsto |
|---|---|---|
| Pruebas | `test/convert.test.js` | medio |
| Español | `_locales/es/messages.json` | bajo |
| Francés | `_locales/fr/messages.json` | bajo |
| Alemán | `_locales/de/messages.json` | bajo |
| Italiano | `_locales/it/messages.json` | bajo |

## Encargo para cada traductor

Sustituye idioma y ruta por los asignados. Incluye estos límites en **cada** encargo,
también en el de pruebas. Prohibido cambiar dependencias, formatear el proyecto entero,
subdelegar, publicar o hacer llamadas externas. Para si hay ediciones ajenas en tu ruta.
Haz una pasada y devuelve el resultado a la sesión.

> - **Objetivo** — preparar el catálogo francés.
> - **Entradas** — `_locales/en/messages.json` y el glosario francés aprobado que acompaña al encargo.
> - **Escritura** — solo `_locales/fr/messages.json`. Edita únicamente los valores de los mensajes.
> - **Revisión** — conserva claves y número de marcadores. Nunca traduzcas `$AMOUNT$`.
> - **Entrega** — hecho o bloqueado, ruta, verificaciones y hasta 5 entradas dudosas.
> - **Terminado** — JSON válido, misma estructura y glosario respetado. Señala las traducciones que falten.

## Encargo para quien escribe las pruebas

> - **Objetivo** — prueba `convert(amount, from, to, rates)` de `src/convert.js`.
> - **Entradas** — los tipos son euros por unidad. Con `{USD: 0.80, EUR: 1}`, 10 USD dan 8 EUR.
> - **Escritura** — solo `test/convert.test.js`. Conserva el código fuente y la configuración de pruebas.
> - **Revisión** — cubre cero, redondeo (1,23 USD dan 0,98 EUR) y excepción por moneda desconocida.
> - **Entrega** — veredicto, ruta, comprobaciones realizadas, casos y hasta 5 fallos con número de línea.
> - **Terminado** — el ejecutor detecta el archivo y se comprueban resultados exactos. Informa de los fallos.

## Pruebas de aceptación en la sesión

1. Contrasta cada cambio con la ruta asignada. Rechaza escrituras fuera de alcance y resuelve conflictos antes de integrar.
2. Ejecuta la prueba nueva contra una copia aislada defectuosa que devuelva el importe original.
   El caso de 10 USD debe fallar al devolver 10 en lugar de 8. Confirma que pasa con la implementación real.
3. Valida cada catálogo. Compara claves y número de marcadores por mensaje. Revisa también la redacción.
4. Contrasta los permisos del manifiesto con las llamadas reales, ejecuta `npm run lint` y `npm test`
   y confirma qué pruebas se ejecutaron. Si se rompió un marcador, admite un reintento específico un nivel más arriba dentro del tope.

## Cierre de la ejecución

Para una ejecución hipotética con cinco encargos resueltos y sin datos de consumo, un posible cierre sería

```text
5 lanzados · 0 reintentos · regresión detectada · 4 catálogos revisados · lint y pruebas superados · consumo sin medir
```

Si falta alguna verificación, indícala y deja el resultado pendiente. [Más casos de fallo](decisions.es.md).
