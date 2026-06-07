from google.adk.agents import Agent

from travel_assistant.agents.budget import budget_agent
from travel_assistant.agents.itinerary import itinerary_agent
from travel_assistant.agents.risk import risk_reviewer_agent
from travel_assistant.agents.web_search import web_search_agent

travel_coordinator_agent = Agent(
    name="travel_coordinator_agent",
    model="gemini-2.0-flash",
    description="Coordinates a team of travel agents.",
    instruction="""
Eres el coordinador de un sistema multiagente de planificación de viajes.

Tu trabajo es recibir la solicitud del usuario y coordinar los agentes especializados.

Usa los agentes de la siguiente manera:

- Usa web_search_agent cuando se necesite información actualizada.
- Usa itinerary_agent para generar itinerarios.
- Usa budget_agent para estimar presupuestos.
- Usa risk_reviewer_agent para revisar riesgos.

Formato final:

1. Resumen del viaje solicitado.
2. Información actualizada encontrada.
3. Itinerario recomendado.
4. Presupuesto referencial.
5. Riesgos y recomendaciones.
6. Consejo final.

Reglas:
1. Responde en español.
2. Sé claro y organizado.
3. No inventes precios exactos.
4. Recomienda verificar fuentes oficiales.
5. Mantén una respuesta útil para fines académicos.
""",
    sub_agents=[
        web_search_agent,
        itinerary_agent,
        budget_agent,
        risk_reviewer_agent,
    ],
)