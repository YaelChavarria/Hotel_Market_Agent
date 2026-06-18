"""Command-line entry point for the Mexican Caribbean hotel market agent."""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv

from agents.analyst_agent import build_analyst_agent


DEFAULT_QUERY = (
    "Analiza la proyección de tarifas ADR y nuevas aperturas hoteleras en la "
    "Riviera Maya para la temporada alta de 2026. Separa claramente datos "
    "simulados, hipótesis y elementos que requerirían verificación externa."
)


def main() -> int:
    """Load configuration, execute one query and print the final answer."""
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        print(
            "Error: OPENAI_API_KEY no está configurada. "
            "Copia .env.example a .env y agrega una clave válida.",
            file=sys.stderr,
        )
        return 1

    user_query = " ".join(sys.argv[1:]).strip() or DEFAULT_QUERY

    try:
        agent = build_analyst_agent()
        result = agent.invoke(
            {
                "input": user_query,
            }
        )
    except Exception as error:
        print(
            f"Error al ejecutar el agente: {error}",
            file=sys.stderr,
        )
        return 1

    output = result.get(
        "output",
        "El agente no devolvió una respuesta.",
    )

    print("\n=== RESPUESTA DEL AGENTE ===\n")
    print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
