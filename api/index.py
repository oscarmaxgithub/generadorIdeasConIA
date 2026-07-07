import os

from fastapi import FastAPI,Depends  # type: ignore
from fastapi.responses import StreamingResponse  # type: ignore
from pydantic import BaseModel  # type: ignore
from fastapi_clerk_auth import ClerkConfig, ClerkHTTPBearer, HTTPAuthorizationCredentials  # type: ignore
from openai import OpenAI  # type: ignore

app = FastAPI()
clerk_config = ClerkConfig(jwks_url=os.getenv("CLERK_JWKS_URL"))
clerk_guard = ClerkHTTPBearer(clerk_config)

class Visit(BaseModel):
    patient_name: str
    date_of_visit: str
    notes: str


system_prompt = """
Se te proporcionan notas escritas por un médico de la visita de un paciente.
Tu trabajo es resumir la visita para el médico y proporcionar un correo electrónico.
Responda con exactamente tres secciones con los encabezados:
### Resumen de la visita para el historial del médico
### Próximos pasos para el médico
### Borrador de correo electrónico para el paciente en lenguaje comprensible para el paciente
"""


def user_prompt_for(visit: Visit) -> str:
    return f"""Crea el resumen, los próximos pasos y el borrador del correo electrónico para:
Nombre del paciente: {visit.patient_name}
Fecha de la visita: {visit.date_of_visit}
Notas:
{visit.notes}"""


@app.post("/api")
def consultation_summary(
    visit: Visit,
    creds: HTTPAuthorizationCredentials = Depends(clerk_guard),
):
    user_id = creds.decoded["sub"]  # Available for tracking/auditing


    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    )

    user_prompt = user_prompt_for(visit)

    prompt = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    stream = client.chat.completions.create(
        model="openrouter/free",
        messages=prompt,
        stream=True,
    )

    def event_stream():
        for chunk in stream:
            text = chunk.choices[0].delta.content
            if text:
                lines = text.split("\n")
                for line in lines[:-1]:
                    yield f"data: {line}\n\n"
                    yield "data:  \n"
                yield f"data: {lines[-1]}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")