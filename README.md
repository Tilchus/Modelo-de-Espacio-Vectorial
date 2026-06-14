# 🧪 Procesamiento del Lenguaje Natural - Modelo de Espacio Vectorial (VSM)

## 🏛️ Instituto Tecnológico Beltrán (ISFT 197)
* **Carrera:** Técnico Superior en Ciencia de Datos e Inteligencia Artificial  
* **Materia:** Técnicas de Procesamiento del Habla  
* **Profesora:** Yanina Escudero  
* **Estudiante:** Silvana Alejandra Gerez  
* **Año:** 2º Año — 2026  

---

## 📌 Visión General del Proyecto
Este proyecto implementa un sistema de **Recuperación de Información** basado en el **Modelo de Espacio Vectorial (Vector Space Model - VSM)**. Su objetivo principal es estructurar texto libre y medir la similitud conceptual entre diferentes documentos de una base de datos de manera geométrica. 

A diferencia de las búsquedas tradicionales por palabras clave exactas (modelos booleanos), este desarrollo permite descubrir relaciones semánticas subyacentes mediante el uso de álgebra lineal y estadísticas de distribución lingüística.

---

## 🛠️ Arquitectura de Componentes (Stack Tecnológico)
El pipeline de procesamiento se apoya en las librerías estándares de la industria de la Inteligencia Artificial en Python:

* **`scikit-learn`**: Núcleo algorítmico utilizado para la extracción de características textuales y el cálculo de matrices de distancia.
* **`seaborn` & `matplotlib`**: Componentes encargados de la abstracción gráfica y visualización de datos.
* **`numpy`**: Soporte computacional para operaciones matriciales optimizadas.

---

## 🧠 Fundamentos Metodológicos

Para transformar el texto humano en variables que una máquina pueda entender y comparar, el software ejecuta dos fases consecutivas:

### 1. Vectorización Estadística (TF-IDF)
El sistema agarra todo tu texto y extrae una lista con todas las palabras únicas (el vocabulario). Cada palabra se convierte en una "dirección" o dimensión en un mapa imaginario. 

Para saber qué peso tiene cada palabra en ese mapa, el algoritmo combina dos métricas descriptivas:
* **Frecuencia de Término (TF)**: Cuenta qué tan seguido aparece una palabra en un texto específico. Si se repite mucho, asume que es importante *para ese texto*.
* **Frecuencia Inversa de Documento (IDF)**: Se fija qué tan común es la palabra en toda la base de datos. Si una palabra aparece en absolutamente todos los textos (como "el", "de", "un"), el sistema le quita peso de forma automática porque estadísticamente no ayuda a diferenciar un documento de otro.

### 2. Similitud del Coseno 
Una vez que el paso anterior convirtió cada documento en una lista de números, el sistema los proyecta en el mapa matemático como si fueran **flechas que salen desde un mismo centro**.

Para saber qué tanto se parecen dos textos, el algoritmo no cuenta la cantidad de palabras que tienen en común, sino que **mide el ángulo que se forma entre sus flechas**:

* **Flechas apuntando para el mismo lado (Ángulo de 0° / Resultado = 1.00)**: Significa que los documentos comparten el mismo sentido conceptual y la misma temática. Hay una identidad semántica absoluta (100% de similitud).
* **Flechas en direcciones totalmente distintas (Ángulo de 90° / Resultado = 0.00)**: Significa que los textos no cruzan ninguna palabra clave. Son completamente ajenos entre sí en el espacio geométrico.
* **Valores intermedios (como `0.48` u `0.26`)**: Te indican, como si fuera una aguja o un velocímetro, qué tan alineados o desviados están los enfoques de los documentos analizados.



---

## 🎨 Visualización(Mapa de Calor)
Para que el análisis sea interpretable instantáneamente por un rol gerencial o de mánagement, el sistema traduce la matriz de datos abstracta en una interfaz gráfica basada en color:

* **Paleta Secuencial (`YlGnBu`)**: Utiliza una transición de Amarillo (baja similitud) a Verde y Azul Profundo (máxima similitud). El cerebro humano decodifica los patrones de color mucho más rápido que las planillas numéricas decimales.
* **Grillado Técnico**: Incorpora líneas de separación sutiles (`0.5px`) para aislar los cruces de variables y permitir auditorías rápidas de la base de conocimiento en pantallas de alta resolución.

---

## 🚀 Despliegue y Ejecución

1. **Instalar dependencias de entorno**:
   
   pip install numpy
   pip install scikit-learn
   pip install seaborn
   pip install matplotlib
<br>
<h3 align="center">
  <em>🚀 Construyendo el futuro de la IA, paso a paso. 🤖</em>
</h3>
<br>
