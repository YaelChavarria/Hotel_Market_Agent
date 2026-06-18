# Agente de Análisis de Mercado Hotelero del Caribe Mexicano

Proyecto en Python y LangChain que implementa un agente basado en el patrón
ReAct para consultoría hotelera exclusivamente en el estado de Quintana Roo.

## Requisitos

- Python 3.10 o superior
- Git
- Una clave de API de OpenAI

## Instalación rápida

### 1. Crear y activar un entorno virtual

Windows PowerShell:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Copia `.env.example` como `.env` y reemplaza la clave:

```dotenv
OPENAI_API_KEY=sk-proj-tu_clave_real
OPENAI_MODEL=gpt-4o-mini
OPENAI_TEMPERATURE=0
LANGCHAIN_VERBOSE=false
```

### 4. Ejecutar

```bash
python main.py
```

Consulta personalizada:

```bash
python main.py "Analiza ocupación, ADR y RevPAR de Cancún para 2026"
```

## Git

```bash
git init -b main
git add .
git commit -m "feat: create Mexican Caribbean hotel market agent"
```

## Aviso

Las herramientas incluidas utilizan datos simulados y no deben emplearse como
fuente oficial para decisiones de inversión o revenue management.
