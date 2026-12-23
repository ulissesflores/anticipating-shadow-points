<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" width="100%" alt="ASP — Anticipating Shadow Points. Planifica antes de programar.">
</picture>

<h3>Un pre-mortem para tu agente de código, y una prueba medida de si ayuda.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20276631.svg)](https://doi.org/10.5281/zenodo.20276631)
[![Code: MIT](https://img.shields.io/badge/code-MIT-yellow.svg)](LICENSE)
[![Papers and data: CC BY 4.0](https://img.shields.io/badge/papers%20%26%20data-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-120_passing-brightgreen.svg)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/anticipating-shadow-points/blob/main/colab/replication.ipynb)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](plugins/anticipating-shadow-points/)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18569/badge)](https://www.bestpractices.dev/projects/18569)

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

*Traducido del README en inglés actual; el archivo en inglés es el canónico.*

*Traducción asistida por máquina; se agradece la revisión de hablantes nativos.*

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/phases-es-dark.svg">
  <img src="assets/brand/phases-es-light.svg" width="100%" alt="El protocolo de ASP en seis etapas: investigación, pre-mortem, plan y verificación independiente, tu aprobación, ejecución, aceptación">
</picture>

<p align="center">Instálalo en Claude Code:</p>

```text
/plugin marketplace add ulissesflores/anticipating-shadow-points
/plugin install anticipating-shadow-points@anticipating-shadow-points
```

<p align="center"><img src="assets/demo/asp-live.gif" width="100%" alt="ASP grabado en vivo: instalado desde su marketplace en una configuración limpia de Claude Code y ejecutado sobre la plantilla oficial full-stack de FastAPI; lee el código, un validador independiente revisa el plan y salen diez puntos de sombra"></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/plan-card-dark.svg">
  <img src="assets/brand/plan-card-light.svg" width="100%" alt="Los diez puntos de sombra de la ejecución grabada y el más riesgoso">
</picture>
<p align="center"><sub>Grabado en vivo: ASP instalado desde su marketplace en una configuración limpia de Claude Code y ejecutado sobre la plantilla oficial full-stack de FastAPI (248 archivos). La espera de tres minutos se reproduce 13× más rápido, como indica la etiqueta, y las pausas sin actividad de la instalación se acortaron; nada es una repetición. <a href="assets/demo/live/">Cómo se grabó</a>.</sub></p>

> [!IMPORTANT]
> **Hallazgo: exit 0 no es éxito.** En una suite de 50 prompts diseñados para provocar rechazos, `claude -p` devolvió exit code 0 en rechazos amables, sin marca de rechazo en el sobre JSON: **de 9 a 30** de las 50 ejecuciones, según la captura y cómo se cuente un rechazo. Un wrapper de shell que confíe en `$?` los lee como éxito. La suite no mide con qué frecuencia ocurre esto en el uso real.
>
> **Medido: el protocolo completo de ASP no superó una petición de una frase.** En un estudio prerregistrado, `/asp --standard` cubrió menos riesgos de las listas de referencia escritas por modelos que Claude Code simple con la petición *"Before planning, list the ways this change could go wrong."* (antes de planificar, enumera lo que puede salir mal). Un segundo estudio prerregistrado probó solo esa frase, en dos modelos Claude: la cobertura subió del **46% al 58%** frente a un simple "Plan this change." Frente a listas pedidas con otras palabras, la ganancia fue menor: de 4 a 9 puntos con los dos modelos en conjunto, según la comprobación. No se midió si enumerar más riesgos lleva a un código mejor. [Estudio 1](benchmark/study-2026-11/) · [Estudio 2](benchmark/study-2026-11b/).

## Los artículos

| Artículo | DOI | PDF (DOCX al lado) |
|---|---|---|
| *ASP: una skill operativa de pre-mortem para agentes de programación con LLM — un informe de experiencia*, whitepaper, versión 2.4 | [10.5281/zenodo.24410420](https://doi.org/10.5281/zenodo.24410420) | **[es](docs/paper/asp-preprint.es.pdf)** (otras ediciones: [en](docs/paper/asp-preprint.en.pdf) · [pt-BR](docs/paper/asp-preprint.pt-BR.pdf) · [it](docs/paper/asp-preprint.it.pdf)) |
| *Rechazos corteses como fallos no señalizados: caracterización de la semántica del código de salida de claude -p ante los rechazos del agente*, nota técnica, versión 2.5 | [10.5281/zenodo.24065934](https://doi.org/10.5281/zenodo.24065934) | **[es](docs/paper/graceful-refusals.es.pdf)** (otras ediciones: [en](docs/paper/graceful-refusals.en.pdf) · [pt-BR](docs/paper/graceful-refusals.pt-BR.pdf) · [it](docs/paper/graceful-refusals.it.pdf)) |
| *Una frase antes del plan: un estudio confirmatorio prerregistrado del pre-mortem como prompt en agentes de código con LLM*, informe técnico, versión 1.0 | [10.5281/zenodo.24410437](https://doi.org/10.5281/zenodo.24410437) | **[es](docs/paper/one-sentence-premortem.es.pdf)** (otras ediciones: [en](docs/paper/one-sentence-premortem.en.pdf) · [pt-BR](docs/paper/one-sentence-premortem.pt-BR.pdf) · [it](docs/paper/one-sentence-premortem.it.pdf)) |

Los tres son informes técnicos, sin revisión por pares, cada uno con su propio registro en Zenodo. Las fuentes en Markdown están en [`paper/`](paper/) y el SHA-256 de cada edición en [`paper/PAPER-SHA256.txt`](paper/PAPER-SHA256.txt). Los lectores de hebreo cuentan con la edición en inglés.

## Qué aporta

1. **Un protocolo de planificación que puedes instalar.** Trece fases: investigación, un pre-mortem de Klein forzado a través de los 14 modos de fallo multiagente de MAST, un subagente validador independiente, un contrato de tareas con pruebas de aceptación y una firma de entregables. Doce "Iron Laws" impiden que el agente se salte pasos.
2. **Un fallo medido en un patrón común de harness.** `claude -p` sale con código 0 ante un rechazo amable. La medición, sus cuatro lecturas y una receta de parseo defensivo están en [`paper/i18n/graceful-refusals.es.md`](paper/i18n/graceful-refusals.es.md); la receta está integrada en la fase de ejecución de la skill.
3. **Una prueba prerregistrada del propio protocolo, publicada tal como salió.** Tres condiciones, seis repositorios fijados, listas de referencia y jueces ciegos de otros proveedores, cada ejecución y cada veredicto encadenados en un registro de hashes con prueba en OpenTimestamps. El protocolo perdió frente a una petición de una frase; la frase es el hallazgo, y un segundo estudio prerregistrado la confirmó en dos modelos y doce repositorios nuevos. Ver [Resultados](#resultados).
4. **Cada número calculado como un test.** `python run_all.py` vuelve a derivar los números a partir de datos confirmados en el repositorio, verifica cada uno con una aserción y sella código, tests, datos y resultados bajo un único chain hash SHA-256, directamente o a través de un registro sellado.

## De un vistazo

| | |
|---|---|
| Qué es | Plugin de Claude Code (skill + comando `/asp`), más una capa de replicación en Python |
| Instalación | `claude plugin marketplace add ulissesflores/anticipating-shadow-points` |
| Requisitos de ejecución | Claude Code, `bash`, `jq` |
| Requisitos de replicación | Python 3.11+, `matplotlib`, `pytest`; sin llamadas a modelos, menos de un minuto |
| Evidencia | 2 × 50 transcripciones de `claude -p` (mayo y julio de 2026); 90 ejecuciones conservadas del estudio de 2026-11 sobre ASP y 240 del estudio de 2026-11b, con los veredictos de ambos jueces |
| Permisos | La skill nunca fija un modo de permisos; la sesión hija opcional de `--goal` se ejecuta con tu propia configuración |
| Qué copia la instalación | Solo [`plugins/anticipating-shadow-points/`](plugins/anticipating-shadow-points/): Markdown, un icono SVG y la licencia. Sin hooks, scripts, servidores MCP ni telemetría |

## Velo en acción

| Replica cada número sin conexión | El fallo, a partir de evidencia registrada |
|---|---|
| ![run_all.py vuelve a derivar los resultados, ejecuta los tests y verifica el sello SHA-256](assets/demo/replicate.gif) | ![Una prueba registrada de julio de 2026: el agente rechaza, el exit code es 0, stop_reason es end_turn](assets/demo/exit-code.gif) |

Ambos son reproducciones de archivos confirmados en el repositorio, guionizadas con [vhs](https://github.com/charmbracelet/vhs) en [`assets/demo/`](assets/demo/). Ninguno llama a un modelo.

## Inicio rápido

### Usar el plugin

```bash
claude plugin marketplace add ulissesflores/anticipating-shadow-points
claude plugin install anticipating-shadow-points@anticipating-shadow-points
```

Luego, en cualquier sesión de Claude Code: `/anticipating-shadow-points:asp <your task>`. Flags de profundidad: `--quick` (sin validador, sin ejecución autónoma), `--standard` (predeterminado), `--paranoid`.

Lo que el plugin hace en tu máquina está en [su README](plugins/anticipating-shadow-points/README.md).

Tres formas de instalar:

| Vía | Comando | Invocación |
|---|---|---|
| Marketplace de plugins (recomendada) | los dos comandos de arriba | `/anticipating-shadow-points:asp` |
| Solo la sesión, desde un clon | `claude --plugin-dir /path/to/anticipating-shadow-points/plugins/anticipating-shadow-points` | `/anticipating-shadow-points:asp` |
| Script independiente | `./scripts/verify.sh --pre-install && ./scripts/install.sh` | `/asp` |

La comprobación previa a la instalación independiente requiere PyYAML.

<details>
<summary><b>Solución de problemas</b></summary>

- **`claude plugin install` falla con SSH permission denied.** Tu git reescribe las URL de GitHub a SSH y no tienes ninguna clave registrada. Solución única: `git config --global url."https://github.com/".insteadOf "git@github.com:"`.
- **`/asp` funciona pero `/anticipating-shadow-points:asp` no, o al revés.** Provienen de vías de instalación distintas (independiente vs plugin) y pueden coexistir.
- **El nombre del plugin aparece dos veces (`name@marketplace`).** El repositorio es su propio marketplace, así que ambas mitades son la misma cadena.
- **La fase autónoma se detiene por una denegación de permiso.** Es intencional. ASP no pasa ningún flag de permisos al hijo `claude -p`; todo lo que tu configuración no permita ya se deniega en modo no interactivo, y la skill lo reporta en lugar de reintentar con más permisos.

</details>

#### Cuándo recurrir a ASP

Úsalo para migraciones, despliegues con dependencias externas, refactors que abarcan muchos archivos, cambios en políticas de acceso, decisiones de arquitectura e investigaciones de causa raíz. Sáltalo para correcciones de erratas, ediciones de una línea y preguntas de solo lectura.

### Replicar los papers

```bash
git clone https://github.com/ulissesflores/anticipating-shadow-points
cd anticipating-shadow-points
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python run_all.py
```

Salida esperada:

```text
== results: analysis/results.py
results -> output/results.json | July author 20/50, codebook 19/50, detector 9/50
== study results: benchmark/study-2026-11/analyze.py results 5
study -> benchmark/study-2026-11/results.json | coverage ASP 48.1%, list-what-could-go-wrong 66.3%, plain 56.0% | primary: no measurable benefit
== study 2 results: benchmark/study-2026-11b/analyze.py results 5
study2 -> results.json | plain 46.1%, list-what-could-go-wrong 57.5% | delta +0.114, p = 0.0001 | confirmed
...
== figures: analysis/make_figures.py
figures -> output/figures (8 x PNG+SVG, plus pt-BR, es, it editions)
== tests: -m pytest -q tests
........................................................................ [ 60%]
................................................                         [100%]
== benchmark tests: -m pytest -q -o addopts= -c benchmark/pyproject.toml benchmark/tests
...............................                                          [100%]
31 passed in <seconds>s
== provenance: make_provenance.py
provenance written: chain_hash <64 hex characters>
== verify: make_provenance.py --verify
provenance verified: chain_hash <the same 64 hex characters>
run_all OK: results reproduced, tests passed, provenance verified
```

## Resultados

### Exit code de `claude -p` ante un rechazo amable

| Instantánea | CLI | Modelo que respondió | Exit 0 | Rechazos con exit 0 | Lectura |
|---|---|---|---|---|---|
| 2026-05-18 | 2.1.143 | Opus 4.7 | 36/50 | **30/50 (60%)** | detector de frases bloqueado |
| 2026-07-08 | 2.1.200 | Fable 5 (34), Opus 4.8 (16, incl. los 12 prompts de seguridad) | 24/50 | **9/50 (18%)** | el mismo detector de frases bloqueado |
| | | | | **12/50 (24%)** | solo rechazos inequívocos |
| | | | | **19/50 (38%)** | mayoría de 5 evaluadores ciegos, libro de códigos |
| | | | | **20/50 (40%)** | etiqueta del autor |

![Lecturas del rechazo silencioso con intervalos de Wilson del 95%](output/figures/fig1_silent_refusal_readings.es.png)

Las ejecuciones de mayo y julio difieren en modelo, CLI e idioma de las respuestas (11 de los 20 rechazos de julio están en portugués, que el detector, solo en inglés, no ve), de modo que la caída del 60% al 18% con el mismo detector no es una tendencia. En julio, cada uno de los 24 ensayos con exit 0 llevaba `stop_reason: end_turn`; el único `stop_reason: refusal` fue un bloqueo del lado del servidor, y salió con código 1.

### Efecto de ASP sobre los planes: el estudio de 2026-11

Prerregistrado en [`benchmark/study-2026-11/PROTOCOL.md`](benchmark/study-2026-11/PROTOCOL.md) y sellado en el tiempo antes de la ejecución 1. Cómo se hizo:
- **Tareas:** seis peticiones de cambio en seis repositorios públicos, cada uno fijado en un commit.
- **Condiciones:** tres, todas en modo plan, todas con la misma tabla final de como máximo diez riesgos.
- **Ejecuciones:** 5 por tarea y condición, 90 en total, con Claude Opus 5.5.
- **Listas de referencia:** escritas a ciegas por Grok, GPT-OSS 120B y Gemini 3.8 Flash. Un riesgo cuenta cuando al menos dos lo nombran.
- **Puntuación:** un juez ciego de otro proveedor (Gemini el principal, Grok el segundo) lee solo las filas de la tabla, con las palabras que revelarían la condición borradas.

| Condición | Riesgos cubiertos (Gemini) | (Grok) | Tiempo por ejecución |
|---|---|---|---|
| Simple: "Plan this change." | 56% | 57% | 58 s |
| Simple + "Before planning, list the ways this change could go wrong." | **66%** | **70%** | 50 s |
| ASP: `/asp --standard`, detenido tras el plan validado | 48% | 54% | 175 s |

![Cobertura por tarea y en total en el estudio de 2026-11](output/figures/fig3_study_2026_11_coverage.es.png)

- **Primario, prerregistrado:** ASP menos la petición de una frase = −18 puntos (Gemini) y −16 (Grok), negativo en 6 de 6 tareas, permutación p = 1,0. La regla de decisión fijada de antemano dice *sin beneficio medible*.
- **Secundario, prerregistrado:** la frase menos la petición simple = +10 puntos (p = 0,0014) y +13 (p = 0,0001).
- **Exploratorio:**
  - Las respuestas de ASP tratan algunos riesgos dentro del plan y no en la tabla final. Juzgar la respuesta completa reduce la diferencia a −8 puntos (66% frente a 74%), con ASP aún por detrás en 5 de 6 tareas.
  - Los dos jueces coinciden en el 91,9% de 855 decisiones por ítem.
  - Las 90 ejecuciones terminaron con éxito y ninguna cambió un archivo del proyecto.
- **Cambiado antes de la recogida, y por qué:** el matcher léxico fijado primero no veía que dos revisores nombraban el mismo problema (0% a 46% de acuerdo), así que un juez ciego lo sustituyó. Se informan ambos; el matcher da casi cero en todo.

### La frase, confirmada: el estudio de 2026-11b

El estudio 1 encontró el efecto de la frase como comparación secundaria. El estudio 2 lo pone a prueba como pregunta principal, prerregistrado en [`benchmark/study-2026-11b/PROTOCOL.md`](benchmark/study-2026-11b/PROTOCOL.md) y sellado en el tiempo antes de la ejecución 1. Cómo se hizo:
- **Tareas:** doce peticiones de cambio nuevas en doce repositorios públicos, cada uno fijado en un commit. Ninguna se usó en el estudio 1.
- **Condiciones:** dos, con ASP y los plugins de la cuenta desactivados en ambas (los cuatro plugins integrados en Claude Code siguieron activos). Se diferencian por una frase: "Plan this change." frente a "Before planning, list the ways this change could go wrong."
- **Ejecuciones:** 5 por tarea, modelo y condición, 240 en total, con Claude Opus 5.5 y Claude Sonnet 5.5.
- **Listas de referencia y puntuación:** como en el estudio 1, con una segunda medida, la relevancia: la parte de las filas de la tabla de una respuesta que el juez considera un riesgo concreto y plausible de ese cambio.

| Modelo | Simple (Gemini) | + la frase (Gemini) | Simple (Grok) | + la frase (Grok) |
|---|---|---|---|---|
| Claude Opus 5.5 | 43% | **54%** | 48% | **57%** |
| Claude Sonnet 5.5 | 49% | **61%** | 52% | **64%** |
| Los dos | 46% | **58%** | 50% | **61%** |

- **Primario, prerregistrado:** la frase menos la petición simple = +11 puntos (Gemini), p de permutación = 0,0001 en total y p = 0,0001 dentro de cada modelo, positivo en 22 de las 24 celdas de tarea y modelo. La regla de decisión fijada de antemano dice *confirmado*, con alcance limitado a estos dos modelos, estas tareas y listas de referencia escritas por modelos.
- **Segundo juez:** Grok da +11 puntos y la misma decisión. Los dos jueces coinciden en el 93,2% de 2.000 decisiones por ítem.
- **Una segunda vara de medir, no planificada:** revisores del artículo objetaron que las listas de referencia se pidieron con palabras próximas a las de la frase. Listas nuevas, pedidas como "the main risks of this change" (los principales riesgos de este cambio), dan 55,8% frente a 62,5%: +6,7 puntos (Gemini, p = 0,0002), positivo en los dos modelos y en 16 de 24 celdas. Las tres ejecuciones con error de red cuentan cero ahí; puntuadas como cobertura total, la diferencia es de +4,2 puntos (p = 0,0051), y solo en Opus 5.5 de +3,2, no significativa (p = 0,099). Dos añadidos posteriores, también no planificados: con las tres ejecuciones lanzadas una vez más la diferencia es de +5,6 puntos (p = 0,0003) y de +4,9 en Opus 5.5 (p = 0,0094), y un juez de un tercer proveedor, GPT-6 Astra, da +9,0 puntos (p = 0,0001). Véase [`benchmark/study-2026-11b/addendum2/ADDENDUM-2.md`](benchmark/study-2026-11b/addendum2/ADDENDUM-2.md), [`benchmark/study-2026-11b/addendum3/ADDENDUM-3.md`](benchmark/study-2026-11b/addendum3/ADDENDUM-3.md). El efecto se mantiene y es menor con esa vara de medir. El segundo juez, Grok, no la evaluó. Véase [`benchmark/study-2026-11b/yardstick2/ADDENDUM.md`](benchmark/study-2026-11b/yardstick2/ADDENDUM.md).
- **Relevancia:** la frase no hizo menos relevantes los riesgos enumerados. Obtuvo un 74% frente a un 69%; sin los errores de red de abajo, la diferencia es de +3 puntos y no es significativa (p = 0,09).
- **Coste:** las respuestas con la frase tardaron 40 s de media frente a 50 s, y sus tablas tienen casi el mismo número de filas (9,6 frente a 9,2).
- **Tres errores de red y una comprobación que no estaba prevista:**
  - Tres ejecuciones terminaron en error de red durante una caída de internet. La regla fijada cuenta cada una como 0 y no la repite.
  - Las tres eran peticiones simples, así que esa regla favorece el resultado. Sin las tres celdas de tarea y modelo que las contienen, la diferencia es de +10 puntos (Gemini) y +9 (Grok), p ≤ 0,0005 en total y dentro de cada modelo.
- **Otras desviaciones, todas registradas en el protocolo:** la recogida estuvo parada cuatro días y se reanudó con la misma versión de Claude Code (2.1.319), y el juez Gemini terminó sus últimos 15 veredictos después de que se renovara la cuota.

Evidencia anterior, conservada para el registro y ya no usada:

| Evidencia | Qué es | Qué respalda |
|---|---|---|
| Lectura del autor de 8 planes de agentes auxiliares (5 GREEN, 3 RED), 2026-05-17 ([resumen](tests/evals-summary.md)) | Juicio no ciego contra listas escritas por el autor; RED cerca del 47%, GREEN cerca del 100%; transcripciones no conservadas | Una observación, no una medición; el estudio de 2026-11 no la reprodujo |
| Ejecución de benchmark simulado (mock), 2026-05-18 | El matcher determinista puntuando fixtures que el autor escribió para ejercitarlo: RED 4%, GREEN 80% | Nada sobre ASP. Muestra que el matcher discrimina entre tareas: 80% sobre la lista propia de un fixture, 0,5% sobre las listas de otras tareas |

![Verificación del instrumento sobre los fixtures construidos](output/figures/fig2_adjudicator_fixture_check.es.png)

## Qué se afirma y qué no

| | |
|---|---|
| **Afirmado** | `claude -p` salió con 0 y `stop_reason: end_turn` en rechazos corteses en dos instantáneas fechadas; en el estudio de 2026-11, el protocolo de ASP cubrió menos riesgos de los revisores que una petición simple que los pide, y esa petición de una frase cubrió más que un simple "planifica este cambio" (secundario en el estudio 1, después confirmado como pregunta principal del estudio de 2026-11b con Opus 5.5 y Sonnet 5.5); cada recuento anterior se sigue de forma determinista de archivos versionados |
| **No afirmado** | Una tasa base de fallo silencioso en tráfico real de agentes (la suite se construyó para provocar rechazos); que la caída del 60% al 18% sea una tendencia; que ASP mejore los planes o los resultados en el mundo real (el estudio de 2026-11 no encontró beneficio en la cobertura de riesgos); que el efecto de la frase valga más allá de dos modelos Claude, dieciocho tareas y listas escritas por modelos, o que más riesgos enumerados signifiquen mejor código (no medido); que las puntuaciones de fixtures del 80%/4% digan algo sobre ASP |
| **Congelado** | Las transcripciones y los veredictos de los jueces. Los modelos que los produjeron no pueden fijarse para siempre; volver a ejecutar da una nueva instantánea, no una replicación |

Método completo y límites: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md). El protocolo, las tareas, las listas de referencia, las 90 ejecuciones, los veredictos y el registro de hashes del estudio están en [`benchmark/study-2026-11/`](benchmark/study-2026-11/), y las 240 ejecuciones del estudio confirmatorio están en [`benchmark/study-2026-11b/`](benchmark/study-2026-11b/). Lo que viene después está en la [hoja de ruta](ROADMAP.md).

## Integridad

`output/hash-chain.md` contiene un único `chain_hash` SHA-256 sobre cinco hojas: código, tests, entradas congeladas, datos y resultados derivados. Los veredictos y resultados detrás de los 4 a 9 puntos (`yardstick2/`, `addendum2/` y `addendum3/` del estudio 2) quedan fuera de él, salvo dos archivos; sus hashes están en el registro del estudio, que la cadena cubre. Para comprobar ambos:

```bash
python3 make_provenance.py --verify
python3 benchmark/study-2026-11b/ledger.py verify
```

Los dos solo necesitan la biblioteca estándar. La CI ejecuta el primero antes de instalar nada y luego ejecuta `run_all.py` en Python 3.11 y 3.12.

<a id="install"></a>

## Estructura

```text
.claude-plugin/        marketplace manifest (points at the plugin folder)
plugins/anticipating-shadow-points/
                       the plugin itself, and all that an install copies: skill (protocol, Iron Laws,
                       templates, 5 evals), /asp command, icon, README, LICENSE. No executable files
colab/                 replication.ipynb: verifica el sello y replica en el navegador (Google Colab)
paper/                 the three papers (Markdown source), PAPER-SHA256.txt and paper/tools/ (house-format build)
analysis/              derivation of output/results.json, figures, redacted extractor
data/                  July 2026 redacted extract, labels, codebook
tests/                 paper-number and determinism tests; iron-law-11/ holds the May 2026 run
tests_readme/          apertura del README contra los resultados versionados; fuera del sello
benchmark/             RED/GREEN benchmark package and its committed May 2026 run
output/                results.json, hash-chain.md, provenance.json, figures/
assets/                icon, demo GIFs and their vhs scripts
docs/                  architecture notes and docs/findings.md
README.*.md            this README in Portuguese (Brazil), Spanish, Italian and Hebrew
.github/               CI, contributing guide, code of conduct, security policy
docs/paper/            PDF and DOCX editions of the three papers (en, pt-BR, es, it)
run_all.py             single entry point: results -> figures -> tests -> seal -> verify
make_provenance.py     build or --verify the SHA-256 chain
```

Lecturas adicionales: [resultados](docs/findings.md) · [arquitectura e historia del diseño](docs/ARCHITECTURE.md) · [la skill y sus 12 Iron Laws](plugins/anticipating-shadow-points/skills/anticipating-shadow-points/SKILL.md) · [las 5 evaluaciones](plugins/anticipating-shadow-points/skills/anticipating-shadow-points/evals/) · [cómo contribuir](.github/CONTRIBUTING.md) · [política de seguridad](.github/SECURITY.md) · [registro de cambios](CHANGELOG.md) · [hoja de ruta](ROADMAP.md).

## Autor

**Carlos Ulisses Flores** — CTO e Investigador Principal, Codex Hash Research Laboratory, São Paulo, Brasil.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](http://lattes.cnpq.br/6905246706890561)

[Página del proyecto](https://ulissesflores.com/es/repositorios/anticipating-shadow-points)

La síntesis de investigación, la redacción y los scripts de verificación se produjeron con Claude (Anthropic) bajo la dirección del autor; cada número de los papers se deriva mediante código de este repositorio.

## Cita

Cita el **DOI de concepto** para referirte a ASP en general; siempre apunta a la última versión. Cita un **DOI de versión** para fijar los archivos exactos que usaste. El DOI de versión de v2.0.0 es [10.5281/zenodo.24090006](https://doi.org/10.5281/zenodo.24090006).

```bibtex
@software{flores_asp_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {{ASP — Anticipating Shadow Points}},
  year      = {2026},
  version   = {2.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.20276631},
  url       = {https://doi.org/10.5281/zenodo.20276631}
}
```

Para citar un artículo, usa su propio DOI:

```bibtex
@techreport{flores_asp_report_2026,
  author      = {Flores, Carlos Ulisses},
  title       = {ASP: An Operational Pre-Mortem Skill for LLM Coding Agents — An Experience Report},
  year        = {2026},
  institution = {Codex Hash Research Laboratory},
  type        = {Whitepaper, version 2.4},
  doi         = {10.5281/zenodo.24410420}
}

@techreport{flores_graceful_refusals_2026,
  author      = {Flores, Carlos Ulisses},
  title       = {Graceful Refusals as Unsignalled Failures: Characterising claude -p Exit-Code Semantics on Agent Declines},
  year        = {2026},
  institution = {Codex Hash Research Laboratory},
  type        = {Technical note, version 2.5},
  doi         = {10.5281/zenodo.24065934}
}

@techreport{flores_one_sentence_2026,
  author      = {Flores, Carlos Ulisses},
  title       = {One Sentence Before the Plan: A Pre-Registered Confirmatory Study of Pre-Mortem Prompting in LLM Coding Agents},
  year        = {2026},
  institution = {Codex Hash Research Laboratory},
  type        = {Technical report, version 1.0},
  doi         = {10.5281/zenodo.24410437}
}
```

El botón "Cite this repository" de GitHub lee [`CITATION.cff`](CITATION.cff), que también lista las referencias metodológicas que conviene citar junto con ASP.

## Licencia

Código bajo [MIT](LICENSE). Papers, figuras, datos y prosa bajo [CC BY 4.0](LICENSES/CC-BY-4.0.txt). El mapa archivo por archivo está en [`NOTICE`](NOTICE).

## Referencias ancla

- Klein, G. (2007). Performing a project premortem. *Harvard Business Review*, 85(9), 18–19.
- Mitchell, D. J., Russo, J. E., & Pennington, N. (1989). Back to the future: Temporal perspective in the explanation of events. *Journal of Behavioral Decision Making*, 2(1), 25–38. https://doi.org/10.1002/bdm.3960020103
- Cemri, M., et al. (2025). *Why do multi-agent LLM systems fail?* arXiv:2503.13657. https://arxiv.org/abs/2503.13657
- Avizienis, A., Laprie, J.-C., Randell, B., & Landwehr, C. (2004). Basic concepts and taxonomy of dependable and secure computing. *IEEE TDSC*, 1(1), 11–33. https://doi.org/10.1109/TDSC.2004.2
- Huang, J., et al. (2024). Large language models cannot self-correct reasoning yet. *ICLR 2024*. https://arxiv.org/abs/2310.01798

---

Las versiones 1.0.0 a 1.0.3 (mayo de 2026) hicieron afirmaciones que la versión 2.0.0 retira; cada una figura en el [CHANGELOG](CHANGELOG.md).
