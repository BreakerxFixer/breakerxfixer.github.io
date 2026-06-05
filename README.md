# Breaker x Fixer

Laboratorio técnico de seguridad ofensiva y defensiva: CTF, aprendizaje guiado, terminal en el navegador y progreso medible en rankings.

**Breaker x Fixer** es la plataforma web de [Kyrox, 0xWinter y Areman](https://breakerxfixer.online/aboutus.html) para quienes quieren practicar de verdad: resolver retos, automatizar en Bash, usar una terminal integrada sin instalar herramientas locales y ver cómo suben puntos y rango. No es solo un catálogo de enlaces: une **track Breaker** (ofensivo), **track Fixer** (defensivo), writeups, concursos y clasificación en un mismo flujo, con interfaz oscura tipo “OS de laboratorio” y soporte bilingüe (ES / EN).

**Sitio en producción:** [**https://breakerxfixer.online/index.html**](https://breakerxfixer.online/index.html)

---

## La idea en una frase

Llevar el pulso de tu práctica en seguridad en un solo sitio: **romper** retos CTF, **arreglar** y endurecer con Learn, **validar** en la terminal BXF y **medir** el progreso en el leaderboard—sin saltar entre notas, VMs sueltas y hojas de cálculo de puntos.

---

## Para quién es

- **Quien entrena CTF:** grid unificado, temporadas, flags `bxf{...}`, concursos con envío desde la terminal.
- **Quien quiere base sólida en Linux y Bash:** rutas Learn con lecciones, objetivos claros y validación en sandbox.
- **Quien documenta y comparte:** writeups técnicos (a menudo desbloqueados tras completar el solve en la plataforma).
- **Quien compite o enseña en clase:** rankings globales, separación Red/Blue, eventos tipo repaso y paneles de concurso.
- **Quien cuida la privacidad:** cuentas seudónimas, sin PII obligatorio; política explícita en [Privacidad](https://breakerxfixer.online/privacy.html).

---

## Qué hace la plataforma (en lenguaje humano)

### Inicio — [Portada](https://breakerxfixer.online/index.html)

Dos tracks visibles de un vistazo: **Breaker** (CTF, terminal) y **Fixer** (Learn, leaderboard). HUD con rango, puntos y acceso a cuenta. Cambio de idioma desde la barra superior.

### CTF — Track Breaker

Tablero de misiones con búsqueda y filtros por categoría y dificultad. Retos conectados a APIs/objetivos reales del lab. Flags validadas contra el backend; puntos y progreso sincronizados con tu perfil.

### Learn OS — Track Fixer

Catálogo de lecciones **Linux** y **Bash** por niveles. Cada módulo abre un entorno integrado: instrucciones, terminal embebida y editor de scripts. Al enviar, el sandbox ejecuta tu solución y aplica el mismo validador que en la terminal completa.

### BXF Terminal

Shell en el navegador (estilo Arch + xterm): sistema de archivos virtual persistente, `curl`, codificación/decodificación, hashes, Python ligero, editores `nano`/`nvim` simulados y comandos de pentest “teatralizados” donde el sandbox lo limita. Modo **embed** para Learn; modo **concurso** con editor lateral y `contest_submit`.

### Leaderboard

Clasificación global y por temporadas, vistas Red Team / Blue Team / amigos, podio y tabla con búsqueda. Progreso Learn y solves CTF reflejados en puntos y tiers de rango.

### Writeups

Archivo de walkthroughs y notas de máquinas. Búsqueda por nombre, tags y dificultad; contenido bilingüe donde aplica.

### Concursos

Eventos con retos Q01–Q05 (incl. sesiones de **repaso**), envío de scripts, validación local estricta en cliente y confirmación en servidor (Supabase). Leaderboard dedicado por concurso.

### Cuenta y comunidad

Registro/login (Supabase Auth), avatar, amigos, chat ligero, tutoriales guiados por página y panel de cuenta. Todo enlazado al mismo progreso en el grid.

---

## Por qué Breaker x Fixer y no “otro sitio CTF”

- **Un solo viaje:** de “abro un reto” a “pruebo en terminal”, “valido flag” y “subo en ranking” sin cambiar de herramienta.
- **Breaker y Fixer juntos, pero ordenados:** ofensivo y defensivo comparten plataforma, no se mezclan en una lista caótica.
- **Terminal de verdad (en el navegador):** no es un PDF de ejercicios; es un VFS, scripts y validadores que responden a lo que escribes.
- **Progreso con sentido:** writeups, Learn y CTF alimentan el mismo perfil; el leaderboard no es decorativo.
- **Experiencia cuidada:** diseño responsive, tokens visuales BXF, tutoriales contextuales y textos ES/EN en la navegación.

---

## Cómo probarlo

### Usar la web publicada (recomendado para clase)

No hace falta clonar el repo: entra en [**https://breakerxfixer.online/index.html**](https://breakerxfixer.online/index.html), crea una entidad (cuenta) y abre CTF, Learn o Terminal desde el menú.

### Desarrollo local (sitio estático + GitHub Pages)

Requisitos habituales: navegador moderno; para funciones completas, variables de Supabase en el cliente (como en producción).

```bash
# Desde la raíz del repositorio — servir archivos estáticos
npx --yes serve .
# o, con Python:
python -m http.server 8080
```

Abre `http://localhost:8080/index.html`. Algunas RPC (auth, flags, concursos) requieren el proyecto Supabase configurado; sin eso, la UI y la terminal local siguen siendo explorables.

### Frontend React (capa nueva en `frontend/`)

```bash
cd frontend
npm install
cp .env.example .env   # VITE_SUPABASE_URL, VITE_SUPABASE_ANON_KEY, VITE_FASTAPI_URL
npm run dev
npm run build
```

Detalle en [`frontend/README.md`](frontend/README.md).

### Backend opcional (FastAPI)

```bash
cd backend
pip install -r requirements.txt
# Configurar según tu entorno; ver rutas en backend/
```

---

## Estructura del repositorio (resumida)

| Área | Contenido |
|------|-----------|
| Raíz (`*.html`, `main.js`, `styles.css`) | Sitio legacy/publicado: portada, CTF, Learn, terminal, leaderboard, writeups, concursos |
| `terminal.html` | Terminal BXF, `CHALLENGE_DB`, validadores Learn, modo concurso/repaso |
| `learn.html` + `learn.css` | Catálogo y entorno integrado de lecciones |
| `js/` | Lógica CTF, concursos, admin, hub de writeups |
| `css/bxf/` | Design system, layout responsive, leaderboard, experiencia |
| `frontend/` | SPA React/Vite (migración progresiva) |
| `backend/` | API FastAPI complementaria |
| `_includes/`, `_layouts/` | Fragmentos Jekyll/HTML reutilizables |
| `scratch/` | Scripts SQL, migraciones y prototipos |

---

## Detalle técnico (opcional)

| Área | Tecnología |
|------|------------|
| Sitio principal | HTML, CSS, JavaScript vanilla |
| Terminal | xterm.js, VFS en `localStorage`, intérprete Bash simplificado |
| Auth y datos | [Supabase](https://supabase.com) (Auth, Postgres, RPC) |
| Frontend nuevo | React, Vite, React Router, TanStack Query |
| Backend | Python, FastAPI |
| Despliegue | GitHub Pages → [breakerxfixer.online](https://breakerxfixer.online/index.html) |

**Versión de referencia (terminal):** build `2.6.58` (parámetro `?v=` en embed Learn).

---

## Enlaces rápidos

| Recurso | URL |
|---------|-----|
| **Inicio** | [https://breakerxfixer.online/index.html](https://breakerxfixer.online/index.html) |
| CTF | [https://breakerxfixer.online/ctf.html](https://breakerxfixer.online/ctf.html) |
| Learn | [https://breakerxfixer.online/learn.html](https://breakerxfixer.online/learn.html) |
| Terminal | [https://breakerxfixer.online/terminal.html](https://breakerxfixer.online/terminal.html) |
| Leaderboard | [https://breakerxfixer.online/leaderboard.html](https://breakerxfixer.online/leaderboard.html) |
| Writeups | [https://breakerxfixer.online/writeups.html](https://breakerxfixer.online/writeups.html) |
| Concursos | [https://breakerxfixer.online/contests.html](https://breakerxfixer.online/contests.html) |
| Privacidad | [https://breakerxfixer.online/privacy.html](https://breakerxfixer.online/privacy.html) |

---

**Breaker x Fixer:** del pendiente al solve, con terminal, Learn y rankings en un solo laboratorio.

*BREAKING THINGS JUST TO FIX IT*
