# Securex Spain - Core Engine IA 3.5 🚀

Prototipo de producción para un sistema **RAG (Retrieval-Augmented Generation)** asíncrono y modular, diseñado para la auditoría, consulta y recuperación inteligente de normativas internas y políticas de seguridad corporativa para **Securex España**.

Este motor expone una API REST moderna capaz de segmentar documentación técnica, indexarla vectorialmente en memoria y resolver consultas complejas sin alucinaciones, utilizando capacidades de razonamiento semántico de última generación.

---

## 🛠️ Stack Tecnológico & Arquitectura

El proyecto está diseñado bajo una arquitectura limpia dividida en capas (`Repository`, `Services`, `Routes`), garantizando el desacoplamiento, la escalabilidad y la facilidad de mantenimiento.

*   **Framework Backend:** [FastAPI](https://fastapi.tiangolo.com/) - Implementación 100% asíncrona (`async/await`) utilizando el nuevo ciclo de vida `lifespan` para una gestión eficiente de hilos sin bloqueos (*event loop*).
*   **Orquestador de LLM:** [Google AI Studio SDK](https://ai.google.dev/) - Conexión nativa con el modelo **Gemini 3.5 Flash**, seleccionado por su ultra-baja latencia, ventana de contexto masiva y eficiencia de costes.
*   **Procesamiento Vectorial (Embeddings):** [Sentence-Transformers](https://sbert.net/) (`all-MiniLM-L6-v2`) ejecutado localmente para vectorizar fragmentos semánticos con alta precisión.
*   **Base de Datos Vectorial:** [FAISS (Facebook AI Similarity Search)](https://github.com/facebookresearch/faiss) - Indexación y búsqueda por similitud de cosenos en memoria a alta velocidad.
*   **Validación de Datos:** [Pydantic v2](https://docs.pydantic.dev/) - Control estricto de contratos de datos entrantes y tipado estático.
*   **Despliegue & Contenerización:** Contenerizado de forma nativa mediante **Docker** optimizado para despliegues ligeros e independientes del entorno.

---

## 🧭 Flujo Técnico del Sistema (RAG Pipeline)

1.  **Ingesta Semántica (Chunking):** Durante el arranque de la aplicación (`lifespan startup`), el sistema lee el archivo `normativas_securex.txt`, elimina redundancias y fragmenta el texto utilizando delimitadores estructurales (`\n\n`) para preservar el contexto de los párrafos.
2.  **Indexación Vectorial:** Cada fragmento es transformado en un vector denso a través de `SentenceTransformer` y se almacena en un índice FAISS local.
3.  **Recuperación (Retrieval):** Cuando un usuario realiza una consulta mediante HTTP POST en `/api/ask`, la pregunta se vectoriza y FAISS extrae los fragmentos con mayor similitud semántica.
4.  **Generación Enriquecida (Augmentation):** Se inyecta el contexto recuperado en un prompt estructurado con directrices de seguridad de información (diseñado para mitigar alucinaciones) y se delega la respuesta a **Gemini 3.5 Flash**.

---

## ⚙️ Instalación y Uso Local

### Prerrequisitos
*   Python 3.10 o superior (Compatible con Python 3.13)
*   Una `GEMINI_API_KEY` de Google AI Studio.

### Pasos de Configuración

1. **Clonar el repositorio:**
   
```bash
   git clone [https://github.com/TU_USUARIO/securex-ia-core.git](https://github.com/TU_USUARIO/securex-ia-core.git)
   cd securex-ia-core

Configurar Variables de Entorno:
Crea un archivo .env en la raíz del proyecto:

Fragmento de código
   GEMINI_API_KEY=tu_clave_privada_aquí
Instalar Dependencias:

Bash
   pip install -r requirements.txt
Ejecutar la Aplicación:

Bash
   python main.py
El servidor se levantará en http://127.0.0.1:8000. Puedes acceder a la documentación interactiva y realizar pruebas directamente desde Swagger UI en http://127.0.0.1:8000/docs.

🐳 Execution con Docker
El proyecto incluye un entorno preconfigurado para producción mediante Dockerfile:

Bash
# Construir la imagen
docker build -t securex-ia-core .

# Ejecutar el contenedor pasando la variable de entorno
docker run -d -p 10000:10000 -e GEMINI_API_KEY="tu_api_key" securex-ia-core