# Análisis y Resultados

El control de calidad confirmó que la secuencia correspondía a ADN válido: 4179 nucleótidos, un contenido GC del 50,25 % dentro del rango esperado para Neisseria y ausencia de caracteres no estándar, por lo que no requirió correcciones para su análisis bioinformático.

La búsqueda de ORFs mostró un patrón simple y consistente: ORFfinder identificó un único marco de lectura principal que abarca toda la secuencia. Este ORF define un CDS continuo de 4179 nucleótidos que codifica una proteína de 1392 aminoácidos. La anotación como “partial start” sugiere que el fragmento podría corresponder a una región genómica ligeramente incompleta en el extremo 5’, lo que explicaría la ausencia de un codón de inicio definido, aunque el resto de la región codificante es coherente y completa. El gen identificado corresponde a rpoB, que codifica la subunidad β de la ARN polimerasa.
```{figure} ./images/ORF_orf.png
---
name: fig-orf
---
ORF encontrados ([🔍 Abrir en nueva pestaña](./images/ORF_orf.png))
```

El análisis BLASTN mostró una coincidencia del 100 % con múltiples cepas de Neisseria gonorrhoeae, lo que indica que el fragmento es idéntico al presente en esos genomas.
```{figure} ./images/Neisseria_gonorrhoeae.jpeg
---
name: fig-neisseria-gonorrhoeae
---
Organismo identificado ([🔍 Abrir en nueva pestaña](./images/Neisseria_gonorrhoeae.jpeg))
```
El análisis BLASTP reveló identidad del 100 % con dos secuencias anotadas como RpoB y valores ligeramente inferiores (99,93 %) para el resto de las referencias. Esta diferencia mínima se explica por una única sustitución de aminoácido entre la proteína deducida y algunas de las secuencias de referencia. La variación es no sinónima y refleja polimorfismo natural entre cepas. Aunque el ADN comparado coincide por completo con algunos genomas, la proteína de referencia empleada por BLASTP procede de una cepa que porta esa variante puntual, por lo que el alelo analizado puede considerarse completo y funcional, con una única divergencia respecto a ciertas anotaciones.

Para evaluar la conservación evolutiva se incorporaron proteínas homólogas de otras ocho especies distribuidas a lo largo de una distancia filogenética creciente (del mismo género a órdenes y clases distintas).
```{figure} ./images/COBALT_multi-alignment.svg
---
name: fig-cobalt-multi-alignment
---
Multi-alignment of Neisseria gonorrhoeae and other 8 species ([🔍 Abrir en nueva pestaña](./images/COBALT_multi-alignment.svg))
```

El alineamiento múltiple muestra una conservación prácticamente absoluta entre la proteína obtenida y las secuencias RpoB del género Neisseria.
```{figure} ./images/PROSITE_protein_domains.png
---
name: fig-protein-domains
---
Dominios PFAM de RpoB ([🔍 Abrir en nueva pestaña](./images/PROSITE_protein_domains.png))
```
Los siete dominios PFAM de la subunidad β presentan un patrón evolutivo muy claro: los núcleos estructurales de cada dominio, formados por haces de hélices y algunas hojas internas, están extraordinariamente conservados en todas las especies analizadas, lo que refleja su papel esencial dentro del complejo catalítico. La variabilidad se concentra casi exclusivamente en los loops expuestos, donde se observan inserciones, deleciones y sustituciones específicas de cada familia que no alteran el plegamiento interno. Los dominios 1, 3, 4 y gran parte del 7 constituyen la fracción más rígida y conservada del enzima, mientras que los dominios 2, 5, 6 y los segmentos periféricos del dominio 7 acumulan la mayor parte de los cambios, actuando como “asas” flexibles que se expanden o contraen según el linaje. El resultado global es un mosaico repetido de zonas estructurales muy conservadas alternando con pequeños tramos flexibles.
```{figure} ./images/JALVIEW_conservation.svg
---
name: fig-conservation
---
Analisis de Conservacion Comparativa ([🔍 Abrir en nueva pestaña](./images/JALVIEW_conservation.svg))
```

El análisis de motivos funcionales con PROSITE identificó un motivo característico asociado a regiones catalíticas de RpoB, coherente con los motivos descritos para ARN polimerasas bacterianas. Al comparar esta región con el alineamiento de COBALT, el mismo motivo apareció conservado en todas las especies de la clase Betaproteobacteria.
```{figure} ./images/PROSITE_motif.png
---
name: fig-motifs
---
Motivos funcionales de RpoB ([🔍 Abrir en nueva pestaña](./images/PROSITE_motif.png))
```

Finalmente, el modelo tridimensional generado con AlphaFold mostró la arquitectura típica de la subunidad β de la ARN polimerasa y puso de manifiesto ciertas divergencias en representantes de Gammaproteobacteria, donde se aprecian diferencias conformacionales y elementos estructurales añadidos en regiones periféricas.
```{table}
---
name: table-3d-geom
---
| Ambas proteinas                                                           | N. Gonorrhoeae                                                            | A. allosaccharophila |
|---------------------------------------------------------------------------|---------------------------------------------------------------------------|----------|
| <img src="./images/3DGEOM_pymol_neisseria_gonorrhoeae.png" width="200px">  ([🔍 Abrir en nueva pestaña](./images/3DGEOM_pymol_neisseria_gonorrhoeae.png)) | <img src="./images/3DGEOM_pymol_aeromonas_allosaccharophila.png" width="200px"> ([🔍 Abrir en nueva pestaña](./images/3DGEOM_pymol_aeromonas_allosaccharophila.png)) | <img src="./images/3DGEOM_pymol_both.png" width="200px"> ([🔍 Abrir en nueva pestaña](./images/3DGEOM_pymol_both.png)) |
```
