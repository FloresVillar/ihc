# CC451-lab-09-LCh-Streamlit-groq-v6.pdf

## CURSO: CC451

Laboratorio LEC-LAB - 09

### 1. Introducción

**Objetivo general:** Crear una aplicación tipo chatbot usando streamlit como interfase a una IA generativa usando la API de groq con LangChain.

LangChain es un framework para desarrollar aplicaciones basadas en modelos de lenguaje.

Groq es una API que da acceso a diferentes modelos de lenguaje de código abierto y permite generar respuestas muy rapidas

### 2. Recursos y referencias

0. https://www.python.org/downloads/
1. https://docs.python.org/3.12/
2. https://python.langchain.com/docs/get_started/introduction
3. https://groq.com/
4. https://console.groq.com/playground
5. https://streamlit.io/
6. https://github.com/jmedia65/awesome-streamlit-themes/tree/main/material-design
7. Los archivos de ejemplo proporcionados para el Laboratorio.

### 3. DESARROLLO

1. Crear 2 archivos `apikey.py` y `app01.py`

2. En `apikey.py` creamos una variable groq-api-key que contenga la apikey de groq. Debe crear un usuario en groq.com y su api key estará en https://console.groq.com/keys. P. ej. en el archivo `apikey.py` tendremos algo similar a:

```python
groq-api-key="gsk-mmpW7O1209381093812083129"
```

3. En una consola: Instalamos las siguientes librerias de python utilizando `pip install <nombre_libreria>`

```bash
# streamlit - Para construir la UI con python
# langchain - conectar
# groq
```

4. En `app.py` cargamos la variable groq-api-key como una variable de entorno

```python
import os
from apikey import groq-api-key
# hacemos que pueda leerse en nuestro programa
os.environ['GROQ_API_KEY']= groq-api-key
```

5. En `labchatGroq.py`: incluimos las siguientes instrucciones:

```python
# pip install groq python-dotenv
import os
from groq import Groq
# Si quieres usar la mejor práctica, descomenta las dos líneas siguientes y crea un archivo .env
# from dotenv import load_dotenv
# load_dotenv()

from apikey import groq_apikey

# Definimos constantes para facilitar cambios futuros
MODELO = "openai/gpt-oss-20b"
PROMPT = "Explica la importancia de modelos de lenguaje rápidos"

# Inicializamos el cliente pasando la clave directamente
client = Groq(api_key=groq_apikey)

try:
    # Realizamos la petición a la API
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": PROMPT,
            }
        ],
        model=MODELO,
    )

    # Imprimimos la respuesta
    print("Respuesta de la IA:\n")
    print(chat_completion.choices[0].message.content)

except Exception as e:
    # Capturamos cualquier error (ej. problemas de red, clave inválida)
    print(f"Ocurrió un error al conectar con la API: {e}")
```

Para instalar las librerías puede usar:

```bash
pip install -r requirements.txt
```

Si tiene instaladas todas las librerías necesarias entonces obtendrá una respuesta. Que puede decir sobre la respuesta que obtuvo?

### 4. Ejercicio

**Para entregar en dos partes: La primera parte en el día de la clase:**

Instale y haga correr la aplicación `app.py` provista en el archivo lab09-groq-streamlit-chat-v4.zip. Es una aplicación streamlit que puede correr con el comando

```bash
streamlit run app.py
```

Deberá encontrar algo como esto:

![](CC451-lab-09-LCh-Streamlit-groq-v6_files/img-003-002.png)

1. Personalice la pantalla con un logo con opciones gráficas relativas a su proyecto.

2. Personalice la aplicación utilizando el prompt del sistema y el mejor modelo de lenguaje disponible en groq para:

   a) Crear un Quiz Ingresar un tópico (en el área de medicina) como pregunta de modo que se generen 5 opciones para escoger. El Chat debe calificar la respuesta como valida o invalida. Presente 3 ejemplos en su reporte con sus Screenshots.

   b) Cree Un chat bot especializado en enseñar sobre los tópicos de prevención y seguridad frente a desastres naturales en zonas sismicas, zonas con deslizamientos, frente a peligro de inundaciones. Presente 4 ejemplos de preguntas con sus respectivas opciones de respuestas en su reporte. Muestre los Screenshots.

   c) Cree un chat bot especializado en enseñar un Lenguaje extranjero. Presente una conversación para enseñar el uso de cinco expresiones gramaticales en un lenguaje extranjero que no sea el ingles.

**Para completar y presentar en la próxima clase:**

3. Aplique a su diseño 2 temas que puede encontrar en recursos y referencias #6 https://github.com/jmedia65/awesome-streamlit-themes/tree/main/material-design

4. Modifique la aplicación streamlit para que se puedan hacer consultas multimodales, incluyendo imágenes y audios que el modelo pueda entender (vea los archivos **labvision.py, app-with-vision-updated**).

   a) Crear un chat bot que indique las características usos y contraindicaciones de imagenes de medicamentos. Las imágenes deben poder subirse al sistema por el usuario. Entregar los prompts de sistema, los prompts de usuario y los resultados

   b) Crear un Chatbot que crea preguntas relacionadas con una imagen, a modo de un generador de quiz para estudiantes de zoologia. Entregar los prompts de sistema, los prompts de usuario y los resultados.

**Nota: Al final de la clase haga la primera entrega en un archivo `CC451_lec09_groq_parte1<Nombre_apellido>.zip` con los archivos generados por usted en la clase subalos al sitio web del curso.**

Antes de la próxima clase entregar la segunda parte (todo el proyecto) en un archivo **`CC451_lab09_groq_parte_2<Nombre_apellido>.zip`**
