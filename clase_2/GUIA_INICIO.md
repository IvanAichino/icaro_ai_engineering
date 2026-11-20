# Guía de inicio · Clase 2 (Prompt Engineering)

**Curso AI Engineering · ICARO**

Esta guía te lleva desde **cero** (sin nada instalado) hasta **tener las celdas del notebook corriendo**.
Si ya tenés alguna herramienta instalada, **salteá ese paso** (en Python, si tu versión es anterior a 3.10, actualizala).

Tiempo estimado: 30–40 minutos.

| # | Paso                       | ¿Lo tengo? |
| - | -------------------------- | ----------- |
| 1 | Instalar VS Code           | ☐          |
| 2 | Instalar Python            | ☐          |
| 3 | Instalar Git               | ☐          |
| 4 | Instalar uv                | ☐          |
| 5 | Clonar el proyecto         | ☐          |
| 6 | Instalar dependencias      | ☐          |
| 7 | Configurar tu API key      | ☐          |
| 8 | Abrir y correr el notebook | ☐          |

---

## 1. VS Code (el editor)

**Qué es:** el programa donde vamos a abrir, leer y ejecutar el código. Es gratis.

- Descarga: [https://code.visualstudio.com/](https://code.visualstudio.com/)
- Instalá con todo por defecto (Siguiente → Siguiente → Instalar).
- Abrilo al terminar.

### Extensiones necesarias

Dentro de VS Code, abrí el panel de extensiones (`Ctrl+Shift+X`) e instalá:

1. **Python** (de Microsoft)
2. **Jupyter** (de Microsoft). Es la que permite correr notebooks `.ipynb`.

---

## 2. Python (el lenguaje)

**Qué es:** el lenguaje en el que está escrito el código del curso.

- Descarga: [https://www.python.org/downloads/](https://www.python.org/downloads/) (botón amarillo "Download Python 3.x").
- Necesitás **3.10 o superior** (recomendado 3.12 o 3.13).

> ⚠️ **MUY IMPORTANTE en Windows:** en la primera pantalla del instalador, **tildá la casilla "Add python.exe to PATH"** antes de hacer clic en *Install Now*. Si te la salteás, nada va a funcionar después.

**Verificá que quedó instalado.** Cerrá y volvé a abrir VS Code, abrí una terminal (`Ctrl+ñ` o menú *Terminal → New Terminal*) y escribí:

```powershell
python --version
```

Tiene que responder algo como `Python 3.13.2`.
Si dice *"no se reconoce el comando"*, reinstalá Python tildando la casilla de PATH.

**Mac:** el comando puede ser `python3 --version`.

---

## 3. Git (para descargar el proyecto)

**Qué es:** la herramienta que descarga ("clona") el proyecto desde GitHub y te permite traer las clases nuevas.

- Descarga: [https://git-scm.com/downloads](https://git-scm.com/downloads)
- Instalá con todo por defecto.
- Verificá en una terminal nueva:

```powershell
git --version
```

---

## 4. uv (instala las librerías del proyecto)

**Qué es:** un gestor de paquetes de Python. Crea un entorno aislado (`.venv`) e instala **exactamente** las versiones de librerías que usa la clase, así a todos nos funciona igual.

En la terminal de VS Code, pegá:

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Mac / Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Después **cerrá y reabrí VS Code** y verificá:

```powershell
uv --version
```

Documentación oficial: [https://docs.astral.sh/uv/](https://docs.astral.sh/uv/)

---

## 5. Clonar el proyecto

**Qué es "clonar":** descargar una copia del proyecto desde GitHub a tu computadora.

Repositorio del curso: **`<URL_DEL_REPO>`** 

### Opción A, desde VS Code (la más fácil)

1. `Ctrl+Shift+P` para abrir la paleta de comandos.
2. Escribí **Git: Clone** y presioná Enter.
3. Pegá la URL del repositorio.
4. Elegí una carpeta donde guardarlo (por ejemplo `Documentos`).
5. Cuando pregunte *"¿Querés abrir el repositorio clonado?"*, elegí **Open**.

### Opción B, desde la terminal

```powershell
cd Documentos
git clone <URL_DEL_REPO>
cd <nombre-del-repo>
code .
```

> Si el repo contiene una carpeta por clase, la de esta clase es **`clase_2`**. Abrila en VS Code con *File → Open Folder → clase_2* (así VS Code detecta bien el entorno).

> 🔄 **Para las próximas clases:** no clones de nuevo. Dentro de la carpeta del repo ejecutá `git pull` y se descargan las novedades.

---

## 6. Instalar las dependencias

Con la carpeta `clase_2` abierta en VS Code, en la terminal:

```powershell
uv sync
```

Esto crea la carpeta `.venv` e instala todo lo necesario (OpenAI, Jupyter, etc.). Tarda un par de minutos la primera vez.
Si no tenías Python instalado correctamente, `uv` puede descargar uno por su cuenta.

---

## 7. Configurar tu API key de OpenAI

El notebook llama al modelo de OpenAI, por eso necesita una clave personal (**API key**).

1. Creá una cuenta y generá una clave en: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
   *(La API requiere saldo cargado; con unos pocos dólares alcanza de sobra para el curso.)*
2. En la carpeta `clase_2`, **copiá** el archivo `.env.example` y nombrá la copia **`.env`**:

   ```powershell
   copy .env.example .env
   ```
3. Abrí `.env` y reemplazá `sk-...` por tu clave:

   ```
   OPENAI_API_KEY=sk-tu-clave-real-aqui
   ```
4. Guardá (`Ctrl+S`).

> 🔒 **Nunca compartas tu clave ni la subas a GitHub.** El `.env` ya está en el `.gitignore`, así que Git no lo sube.

---

## 8. Abrir y correr el notebook

### Cómo se lee un notebook

Un archivo `.ipynb` es un documento hecho de **celdas**:

- **Celdas de texto (Markdown):** explicaciones. Se leen, no se ejecutan.
- **Celdas de código (Python):** tienen un botón ▶ a la izquierda. Al ejecutarlas, el resultado aparece **debajo**.

Se leen **de arriba hacia abajo** y **en orden**. Cada celda puede depender de las anteriores (por ejemplo, la sección 0 define funciones que se usan después).

### Pasos

1. En el explorador de VS Code (izquierda), abrí **`2_Prompt_Engineering.ipynb`**.
2. Arriba a la derecha, hacé clic en **Select Kernel** → **Python Environments** → elegí la que dice **`.venv`** (`.venv\Scripts\python.exe`).
   *(El "kernel" es el Python que va a ejecutar las celdas; tiene que ser el del `.venv`, que es donde instalamos todo.)*
3. Ejecutá la **primera celda de código** (la de "Configuración") con el botón ▶ o con **`Shift+Enter`**.
4. Si ves `Modelo: gpt-4o-mini`, ¡está funcionando! 🎉
5. Seguí con las celdas siguientes, una por una.

### Atajos útiles

| Atajo                                     | Qué hace                                   |
| ----------------------------------------- | ------------------------------------------- |
| `Shift+Enter`                           | Ejecuta la celda y baja a la siguiente      |
| `Ctrl+Enter`                            | Ejecuta la celda y se queda ahí            |
| Botón **Run All** (barra superior) | Ejecuta todo el notebook                    |
| Botón **Restart**                  | Reinicia el kernel (útil si algo se rompe) |

### Las celdas `TODO`

Algunas celdas tienen un `TODO`: son ejercicios para que completes vos. Escribí tu solución y ejecutá la celda.

---

## Problemas frecuentes

| Síntoma                                          | Solución                                                                                      |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `python` no se reconoce como comando            | Reinstalá Python tildando **Add python.exe to PATH** y reabrí VS Code.                 |
| `uv` no se reconoce como comando                | Cerrá y reabrí VS Code (o la terminal) después de instalarlo.                               |
| `uv sync` falla o no encuentra el proyecto      | Verificá que estás **dentro de `clase_2`** (`ls` debe mostrar `pyproject.toml`). |
| No aparece el `.venv` al elegir el kernel       | Ejecutá `uv sync` y recargá VS Code (`Ctrl+Shift+P` → *Reload Window*).               |
| `Falta OPENAI_API_KEY en el archivo .env`       | El `.env` no existe, está vacío o en otra carpeta. Revisá el paso 7 y guardá el archivo. |
| Error `401` / *Incorrect API key*             | La clave está mal copiada o tiene espacios. Generá una nueva.                                |
| Error `429` / *insufficient_quota*            | Tu cuenta de OpenAI no tiene saldo. Cargá crédito en la plataforma.                          |
| `ModuleNotFoundError: No module named 'openai'` | El kernel elegido no es el del `.venv`. Volvé a **Select Kernel** (paso 8.2).         |
| PowerShell bloquea scripts                        | Ejecutá una vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.                     |

Si seguís trabado, copiá el **mensaje de error completo** y compartilo en el canal del curso.
