import os

# API Keys (obtén las tuyas gratis)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "su api key aqui")

# Configuración de audio
AUDIO_CONFIG = {
    "sample_rate": 16000,
    "chunk_size": 1024,
    "channels": 1,
    "format": "int16"
}

# Modelos disponibles en Groq (gratis)
MODELS = {
    "fast": "openai/gpt-oss-20b",      # Rápido, bueno para diálogos
    "smart": "openai/gpt-oss-120b",    # Más capaz, algo más lento
    "qwen": "qwen/qwen3.8-27b" # Contexto largo
}
