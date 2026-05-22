import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class VectorRepository:
    def __init__(self):
        # 1. Cargamos un modelo local gratuito para generar los embeddings (vectores)
        # Este modelo transforma cualquier texto en un vector de 384 números.
        self.encoder = SentenceTransformer("all-MiniLM-L6-v2")
        
        # 2. Inicializamos el índice de FAISS. Le decimos que la dimensión es 384.
        self.index = faiss.IndexFlatL2(384)
        
        # 3. Un diccionario simple para asociar un ID numérico con el texto real del documento.
        self.documents = {}
        self._current_id = 0

    async def save_document(self, text: str):
        """Convierte un texto en vector y lo almacena en el índice"""
        # Generamos el embedding del texto
        embedding = self.encoder.encode([text])
        vector = np.array(embedding).astype("float32")
        
        # Lo añadimos a FAISS y guardamos el texto en nuestro diccionario
        self.index.add(vector)
        self.documents[self._current_id] = text
        self._current_id += 1

    async def search_similar(self, query: str, top_k: int = 1) -> str:
        """Busca el texto más parecido a la consulta del usuario"""
        # Convertimos la pregunta del usuario en vector
        query_embedding = self.encoder.encode([query])
        query_vector = np.array(query_embedding).astype("float32")
        
        # FAISS busca los 'top_k' vectores más cercanos
        distances, indices = self.index.search(query_vector, top_k)
        
        # Obtenemos el ID del mejor resultado
        best_match_id = indices[0][0]
        
        # Si existe en nuestro diccionario, devolvemos el texto
        if best_match_id in self.documents:
            return self.documents[best_match_id]
            
        return "No se encontró contexto relevante de seguridad."

# Creamos una única instancia (Singleton) para que toda la app use la misma "BD"
vector_db = VectorRepository()