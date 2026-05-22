import os
import sys

print("==================================================")
print("🚀 SCRIPT DE CONTROL: Forzando descarga del modelo de Embeddings")
print("==================================================")

try:
    print("📦 Importando Hugging Face Hub...")
    from huggingface_hub import snapshot_download
    
    # Este es el modelo ligero estándar que usa sentence-transformers por defecto
    model_id = "sentence-transformers/all-MiniLM-L6-v2"
    
    print(f"\n⬇️ Iniciando descarga visual de: {model_id}")
    print("Si es la primera vez, mostrará barras de progreso a continuación.\n")
    
    # Forzamos la descarga mostrando el progreso nativo en la consola
    snapshot_download(
        repo_id=model_id,
        repo_type="model",
        tqdm_class=None # Permite que use la barra de progreso estándar por defecto
    )
    
    print("\n✅ ¡Descarga completada con éxito en la caché local!")
    print("Ya puedes borrar este archivo y ejecutar 'python main.py' con normalidad.")

except ImportError:
    print("\n❌ Error: No se encuentra 'huggingface_hub'.")
    print("Asegúrate de ejecutar esto en la terminal con tu entorno activo.")
except Exception as e:
    print(f"\n❌ Ocurrió un problema durante la descarga: {e}")

print("==================================================")