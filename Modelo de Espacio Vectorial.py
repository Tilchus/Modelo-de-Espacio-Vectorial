import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

###########################################################
### TAREA - CONSIGNA 3: MODELO DE ESPACIO VECTORIAL    ####
###########################################################
#==========================================#
# 1.Corpus de documentos sobre animales    #
#==========================================#
documents_animales = [
    "El veloz zorro marrón salta sobre el perro perezoso.",  # Doc 1
    "Un perro marrón persiguió al zorro.",                  # Doc 2
    "El perro es perezoso."                                 # Doc 3
]

#===========================================================
# 2.Convertir documentos a vectores usando TF-IDF #
#===========================================================
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents_animales)

#========================================================
# 3.Calcular la similitud del coseno entre los documentos
#========================================================
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

#===============================================
# 4.Explicación analítica por consola y gráfico
#===============================================
if __name__ == "__main__":
    print("=" * 65)
    print("🏛️  INSTITUTO TECNOLÓGICO BELTRÁN - TECNICAS DE PROCESAMIENTO DEL HABLA")
    print("🧪 MÓDULO DE ESPACIO VECTORIAL (VSM) - TRABAJO PRÁCTICO FINAL")
    print("=" * 65)
    
    ###Mostrar la base de conocimiento cargada en memoria##
    print("\n📄 [1] Corpus de Documentos Analizados:")
    for i, doc in enumerate(documents_animales):
        print(f"   • Doc {i+1}: \"{doc}\"")
        
    ###Mostrar el vocabulario generado###
    print("\n🔤 [2] Vocabulario extraído (Dimensiones del Espacio Vectorial):")
    print(f"   {vectorizer.get_feature_names_out()}")
    
    # Imprimir la matriz numérica en la terminal
    print("\n📊 [3] Matriz Numérica de Similitud del Coseno:")
    for i, fila in enumerate(cosine_sim):
        print(f"   • Doc {i+1} contra todos ➡️  [ Doc1: {fila[0]:.2f} | Doc2: {fila[1]:.2f} | Doc3: {fila[2]:.2f} ]")
        
    print("\n" + "-" * 65)
    print("📈 [4] Desplegando gráfico de similitud personalizado en pantalla...")
    print("📌 NOTA: Cierre la ventana del gráfico para finalizar la ejecución.")
    print("-" * 65 + "\n")
    
    ####Renderizado y configuración de la ventana de Seaborn####

    plt.figure(figsize=(8, 6))
    sns.heatmap(
        cosine_sim, 
        annot=True,          # Muestra los valores numéricos dentro de cada celda
        cmap="YlGnBu",       # Paleta personalizada: Amarillo -> Verde -> Azul Profundo
        linewidths=0.5,      # Agrega líneas sutiles de separación entre celdas
        linecolor="white",   # Color blanco para las líneas de separación
        xticklabels=[f"Doc {i+1}" for i in range(len(documents_animales))],
        yticklabels=[f"Doc {i+1}" for i in range(len(documents_animales))]
    )
    
    plt.title("Matriz de Similitud del Coseno (Consigna 3 - Animales)", fontsize=12, pad=15)
    plt.tight_layout()
    plt.show()
    
    print("\n🏁 Ejecución del módulo finalizada de forma segura.")