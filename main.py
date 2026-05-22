import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.routes import router
from app.services import RagService

#Definimos el gestor del ciclo de vida (Lifespan)
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Controla los eventos de arranque y parada del servidor.
    Dispara la ingesta semántica en la BD vectorial FAISS antes de recibir peticiones.
    """
    print("\n" + "="*50)
    print("🤖 CORE IA: Iniciando base de datos vectorial con Gemini 3.5...")
    try:
        # Ejecutamos de forma no bloqueante la lectura del .txt y el cálculo de embeddings
        await RagService.ingest_knowledge()
        print("✅ CORE IA: Ingesta semántica completada con éxito.")
    except Exception as e:
        print(f"❌ CORE IA: Fallo crítico en la ingesta de datos: {e}")
    print("="*50 + "\n")
    
    yield  #La aplicación FastAPI se queda escuchando peticiones
    

    print("🛑 CORE IA: Apagando el motor de inferencia.")

#Inicializamos FastAPI pasándole el lifespan y metadatos
app = FastAPI(
    title="Securex Spain - Core Engine IA 3.5",
    description="Prototipo de sistema RAG asíncrono con Gemini 3.5 Flash para auditoría de normativas internas.",
    version="1.0.0",
    lifespan=lifespan
)

# 3. Acoplamos las rutas de comunicación (Endpoints) bajo el prefijo /api
app.include_router(router, prefix="/api")

if __name__ == "__main__":
    # Arrancamos Uvicorn apuntando a localhost puerto 8000
    # reload=True detecta cambios en archivos y reinicia el servidor automáticamente
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)