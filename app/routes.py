from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import RagService

#Creamos el router
router = APIRouter()

#Definimos el esquema de validación de datos
#Asi forzamos el json structurado
class PreguntaRequest(BaseModel):
    question: str

#Definimos Post para procesar la pregunta del usuario
@router.post("/ask")
async def consultar_seguridad(payload: PreguntaRequest):
    """
    Endpoint asíncrono para interactuar con el sistema RAG de Securex.
    Recibe la pregunta, valida el texto y delega la orquestación a RagService.
    """
    # Validación básica de seguridad: que la pregunta no venga vacía
    if not payload.question.strip():
        raise HTTPException(
            status_code=400, 
            detail="La pregunta no puede estar vacía o contener solo espacios."
        )
    
    try:
        # Mantenemos la cadena asíncrona usando await. 
        respuesta_ia = await RagService.answer_question(payload.question)
        
        return {
            "status": "success",
            "question": payload.question,
            "answer": respuesta_ia
        }
    except Exception as e:
        # Captura de errores internos
        raise HTTPException(
            status_code=500, 
            detail=f"Error interno en el motor de inferencia RAG: {str(e)}"
        )