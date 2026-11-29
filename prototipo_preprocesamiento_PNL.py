import csv, re
from collections import Counter

STOPWORDS = {"el","la","los","las","de","del","un","una","y","o","en","con","por","para","que","es","fue","mi","me","se","su","lo","a"}

def limpiar(texto):
    texto = texto.lower()
    texto = re.sub(r"https?://\\S+|www\\.\\S+", " ", texto)
    texto = re.sub(r"@\\w+|#(\\w+)", r"\\1", texto)
    texto = re.sub(r"[^a-záéíóúüñ\\s]", " ", texto)
    return [t for t in texto.split() if t not in STOPWORDS and len(t) > 2]

with open("Dataset_Demostrativo_PNL.csv", encoding="utf-8-sig") as f:
    datos = list(csv.DictReader(f))

frecuencias = Counter()
for fila in datos:
    tokens = limpiar(fila["texto"])
    frecuencias.update(tokens)
    print(fila["id"], "=>", tokens)

print("\\nTérminos frecuentes:")
for termino, frecuencia in frecuencias.most_common(15):
    print(termino, frecuencia)
