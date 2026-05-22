import os
from google import genai
from dotenv import load_dotenv  
from app.repository import vector_db

# Cargamos las variables del archivo .env al sistema operativo
load_dotenv()

#El cliente lee automáticamente la variable GEMINI_API_KEY que cargó el load_dotenv()
client = genai.Client()

class RagService:
    @staticmethod
    async def ingest_knowledge():
        #Leemos el archivo de normativas,fragmentamos y lo indexamos en el repositorio vectorial
        path_archivo = "normativas_securex.txt"
        
        # Validación de seguridad por si el archivo no existe
        if not os.path.exists(path_archivo):
            print(f"⚠️ Archivo {path_archivo} no encontrado. Saltando ingesta.")
            return

        print(f"📖 Cargando y procesando: {path_archivo}...")
        
        # Leemos el contenido del documento real
        with open(path_archivo, "r", encoding="utf-8") as f:
            contenido = f.read()
        
        # CHUNKING: Separamos el texto por bloques usando el doble salto de línea (\n\n)
        fragmentos = [chunk.strip() for chunk in contenido.split("\n\n") if chunk.strip()]
        
        # Ingesta asíncrona en la base de datos vectorial
        for fragmento in fragmentos:
            # Omitimos líneas decorativas o cabeceras que no aporten valor
            if "MANUAL DE PROCEDIMIENTOS" in fragmento:
                continue
            await vector_db.save_document(fragmento)
            
        print(f"✅ Ingesta completada. {len(fragmentos)} fragmentos indexados con éxito.")
    @staticmethod
    async def answer_question(question: str) -> str:
        #Flujo RAG : Recupera contexto, construye el prompt y consulta a Gemini
        
        #Buscamos en el repositorio el fragmento de texto más similar
        contexto_recuperado = await vector_db.search_similar(query=question, top_k=1)
        
        #Estructuramos el contexto y la pregunta
        prompt_enriquecido = f"""
        Eres el asistente virtual de seguridad de Securex Spain.
        Tu única misión es responder a la pregunta del usuario utilizando exclusivamente la información del Contexto provisto.
        Si la respuesta no se encuentra en el contexto, di amablemente: 'Lo siento, no dispongo de esa información en los manuales de Securex'.
        
        Contexto: {contexto_recuperado}
        Pregunta: {question}
        """
        
        #Llamada asíncrona a la API de Gemini
        try:
            response = client.models.generate_content(
                model='gemini-3.5-flash',
                contents=prompt_enriquecido
            )
            return response.text
        except Exception as e:
            return f"Error en la comunicación con el motor de Gemini: {str(e)}"