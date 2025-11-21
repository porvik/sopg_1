# Flujo de Trabajo

## Control de Calidad Inicial
Se realizó primero un control de calidad para asegurar que la secuencia fuera válida: se limpiaron los formatos, se comprobó que sólo contuviera nucleótidos correctos y se calcularon la longitud y el contenido GC para descartar errores antes del análisis.

## Identificación de ORF
Se pasa la secuencia nucleotídica inicial / de interes por el [Open Reading Frame Finder](https://www.ncbi.nlm.nih.gov/orffinder/) para identificar la **secuencia codificante más larga**. Esta herramienta detecta todos los marcos de lectura posibles y permite seleccionar el ORF continuo con mayor extensión, que normalmente corresponde al gen funcional completo. Una vez obtenido ese ORF principal, guarda la secuencia resultante con el nombre **TESTN_SEQ** y conserva también su traducción a proteína, ya que ambas se emplearán en los análisis posteriores (BLAST, dominios, alineamientos y estructura).

Salidas de este paso son:
```{admonition} Secuencia nucleotídica de interes 
:class: dropdown
ATGAACTATTCGTTTACCGAGAAAAAACGTATCCGTAAGAGTTTTGCAAAGCGGGAAAATGTTTTGGAAGTTCCTTTTCTACTGGCAACCCAAATTGATTCTTATGCGAAATTTTTGCAGCTGGAAAATGCTTTTGACAAACGTACCGATGACGGTCTGCAAGCGGCATTTAATTCTATTTTCCCGATTGTGAGCCACAACGGTTATGCTCGTCTGGAGTTTGTATATTACACGCTGGGCGAGCCTTTGTTCGATATCCCTGAATGTCAATTGCGCGGAATCACTTATGCTGCCCCTCTGCGCGCGCGTATCCGTTTGGTGATTTTGGATAAGGAAGCGTCTAAACCGACGGTAAAAGAAGTTCGTGAAAACGAAGTGTATATGGGCGAAATTCCGTTGATGACCCCGAGCGGTTCTTTTGTGATTAACGGCACAGAGCGTGTGATTGTTTCCCAGTTGCACCGTTCGCCCGGTGTGTTCTTCGAGCATGACAAAGGTAAGACACACTCTTCCGGCAAATTGTTATTCTCCGCCCGCATCATTCCCTACCGTGGTTCATGGTTGGATTTTGAATTTGATCCGAAAGATTTGCTGTATTTCCGTATCGACCGCCGCCGTAAAATGCCGGTAACGATTTTGTTGAAGGCTTTGGGCTACAACAATGAGCAAATCTTGGATATTTTCTACGACAAAGAAACGTTTTATTTGTCTTCAAACGGTGTTCAAACCGATTTGGTCGCAGGCCGTCTGAAAGGCGAAACTGCCAAGGTCGATATCTTGGATAAAGAAGGCAATGTATTGGTTGCCAAAGGTAAGCGCATTACTGCGAAAAATATCCGTGATATTACCAATGCAGGCCTGACCCGTTTGGATGTAGAACAGGAAAGCCTGCTGGGCAAAGCATTGGCTGCCGATTTGATTGATTCGGAAACCGGCGAGGTATTGGCTTCTGCCAATGATGAAATTACAGAAGAGTTGTTGGCCAAATTTGATATTAACGGCGTAAAAGAAATTACGACCCTTTACATCAATGAGTTGGATCAGGGTGCTTATATTTCCAATACCTTGCGCACGGATGAGACTGCCGGCCGGCAGGCGGCGCGTGTTGCGATTTACCGTATGATGCGTCCGGGCGAACCGCCCACCGAAGAGGCGGTCGAGCAATTGTTTAACCGCTTGTTCTTCAGTGAAGACAGCTACGATTTGTCCCGCGTAGGCCGTATGAAATTTAATACGCGCACATACGAACAAAAACTGTCCGAAGCCCAACAAAACTCTTGGTACGGCCGCCTGTTGAACGAGACGTTTGCCGGTGCTGCCGACAAAGGCGGTTATGTCCTGAGCGTCGAAGATATTGTCGCCTCGATTGCGACTTTGGTCGAGTTGCGTAACGGCCATGGCGAAGTGGACGATATCGATCACTTGGGCAACCGTCGAGTACGGTCGGTAGGCGAGCTGACTGAAAACCAATTCCGCAGCGGTTTGGCTCGTGTGGAACGTGCCGTAAAAGAACGTTTGAATCAGGCGGAATCAGAAAACTTGATGCCGCACGACTTGATTAATGCGAAACCCGTTTCTGCCGCCATCAAAGAATTCTTCGGCTCCAGCCAATTGAGTCAGTTTATGGATCAGACCAATCCCTTGTCTGAAGTAACCCATAAACGCCGTGTATCTGCATTGGGCCCGGGCGGTTTGACCCGCGAACGTGCCGGCTTCGAAGTGCGGGACGTGCATCCGACCCACTATGGACGTGTATGTCCTATTGAAACGCCTGAAGGTCCGAACATCGGTTTGATCAACTCATTGTCTGTTTACGCGCGCACCAATGATTACGGTTTCTTGGAAACGCCTTACCGCCGCGTTATTGACGGCAAAGTAACCGAGGAAATTGATTACTTGTCTGCCATCGAAGAAGGCCGCTATGTGATTGCACAGGCGAATGCCGATTTGGATTCAGACGGCAATCTGATTGGCGATTTGGTTACCTGTCGTGAAAAAGGCGAAACCATTATGGCAACGCCCGACCGCGTCCAATATATGGACGTGGCAACCGGTCAGGTGGTATCCGTTGCGGCATCCCTGATTCCGTTCTTGGAACACGATGACGCGAACCGCGCATTGATGGGTGCCAACATGCAACGTCAGGCAGTGCCTTGTCTGCGTCCTGAAAAACCGATGGTCGGTACCGGTATCGAGCGTTCCGTTGCCGTTGACTCTGCTACTGCAATCGTTGCCCGCCGAGGCGGCGTGGTCGAGTATGTCGATGCCAACCGCGTTGTGATCCGTGTCCATGACGACGAAGCGACTGCCGGCGAAGTGGGTGTCGATATTTACAATTTGGTTAAATTCACCCGTTCCAATCAATCTACCAACATCAACCAACGTCCGGCTGTCAAAGCAGGCGATGTTTTGCAACGCGGCGATTTGGTGGCCGACGGCGCGTCCACCGATTTGGGCGAATTGGCTTTGGGTCAAAATATGACCATCGCCTTCATGCCGTGGAACGGTTACAACTACGAAGACTCGATTCTGATTTCCGAAAAAGTGGCTGCGGACGACCGCTATACTTCGATTCACATTGAGGAATTGAATGTCGTTGCCCGCGATACCAAGCTGGGTGCGGAAGACATTACCCGCGATATTCCGAACTTGTCCGAGCGTATGCAAAACCGTTTGGACGAATCCGGTATCGTTTACATCGGTGCGGAAGTAGAAGCCGGCGATGTGTTGGTAGGCAAGGTAACGCCTAAAGGCGAAACCCAGCTGACGCCGGAAGAAAAACTGCTGCGCGCCATCTTCGGCGAAAAAGCGTCTGACGTAAAAGATACTTCATTGCGTATGCCTACCGGTATGAGCGGTACGGTTATCGACGTTCAAGTCTTTACCCGCGAAGGCATCCAACGCGACAAACGCGCCCAATCCATTATCGATTCCGAATTGAAACGCTACCGTTTGGATTTGAACGACCAATTGCGTATTTTCGACAACGACGCATTCGACCGTATCGAGCGTATGATTGTCGGTCAGAAAGCCAACGGCGGTCCGATGAAGCTGGCCAAAGGCAGCGAAATCACGACCGAATATCTGGCGGGTCTGCCGAGCAGGCACGATTGGTTTGATATCCGTTTGACCGATGAAGATTTGGCCAAGCAGTTGGAACTGATTAAATTGAGCCTGCAACAAAAACGCGAAGAAGCGGATGAGTTGTATGAGATCAAGAAGAAAAAACTGACCCAAGGCGACGAGCTGCAACCCGGCGTACAAAAAATGGTGAAAGTCTTTATCGCCATCAAACGCCGTCTGCAAGCCGGTGACAAAATGGCGGGCCGCCACGGTAATAAAGGTGTGGTATCTCGCATTCTGCCTGTGGAAGACATGCCGTACATGGCGGACGGCCGTCCTGTGGACATCGTACTGAACCCGTTGGGCGTACCTTCCCGTATGAACATCGGTCAGATTTTGGAAGTTCACTTGGGTTGGGCGGCAAAAGGTATCGGCGAGCGCATCGACCGTATGCTGAAAGAGCGACGCAAAGCCGGCGAGCTGCGCGAGTTCTTGAACAAACTCTACAACGGCAGCGGTAAGAAAGAAGATTTGGACAGCCTGACTGATGAAGAAATCATCGAATTGGCTTCCAATCTGCGTAAAGGTGCATCTTTCGCCTCTCCTGTATTCGACGGTGCGAAAGAGTCTGAAATCCGCGAAATGTTGAACTTGGCTTACCCAAGCGAAGATCCTGAGGTTGAGAAACTGGGCTTCAACGACAGTAAAACTCAAATCACGCTGTATGACGGCCGTTCAGGCGAAGCATTTGACCGCAAGGTTACAGTCGGTGTGATGCACTATCTGAAACTGCACCACTTGGTTGACGAAAAAATGCACGCGCGTTCTACCGGCCCGTACAGTCTGGTTACTCAACAACCTCTGGGCGGTAAAGCTCAGTTTGGCGGCCAACGTTTCGGTGAGATGGAGGTTTGGGCATTGGAAGCATACGGCGCGGCATACACGCTGCAAGAGATGCTGACTGTGAAGTCTGACGACGTGAACGGCCGTACCAAAATGTACGAAAACATCGTCAAAGGCGAACACAAAATCGATGCCGGTATGCCCGAGTCCTTCAACGTATTGGTCAAAGAGATTCGCTCACTGGGTTTGGATATCGATTTGGAACGCTACTGA
```
```{admonition} Secuencia proteica de interes 
:class: dropdown
MNYSFTEKKRIRKSFAKRENVLEVPFLLATQIDSYAKFLQLENAFDKRTD
DGLQAAFNSIFPIVSHNGYARLEFVYYTLGEPLFDIPECQLRGITYAAPL
RARIRLVILDKEASKPTVKEVRENEVYMGEIPLMTPSGSFVINGTERVIV
SQLHRSPGVFFEHDKGKTHSSGKLLFSARIIPYRGSWLDFEFDPKDLLYF
RIDRRRKMPVTILLKALGYNNEQILDIFYDKETFYLSSNGVQTDLVAGRL
KGETAKVDILDKEGNVLVAKGKRITAKNIRDITNAGLTRLDVEQESLLGK
ALAADLIDSETGEVLASANDEITEELLAKFDINGVKEITTLYINELDQGA
YISNTLRTDETAGRQAARVAIYRMMRPGEPPTEEAVEQLFNRLFFSEDSY
DLSRVGRMKFNTRTYEQKLSEAQQNSWYGRLLNETFAGAADKGGYVLSVE
DIVASIATLVELRNGHGEVDDIDHLGNRRVRSVGELTENQFRSGLARVER
AVKERLNQAESENLMPHDLINAKPVSAAIKEFFGSSQLSQFMDQTNPLSE
VTHKRRVSALGPGGLTRERAGFEVRDVHPTHYGRVCPIETPEGPNIGLIN
SLSVYARTNDYGFLETPYRRVIDGKVTEEIDYLSAIEEGRYVIAQANADL
DSDGNLIGDLVTCREKGETIMATPDRVQYMDVATGQVVSVAASLIPFLEH
DDANRALMGANMQRQAVPCLRPEKPMVGTGIERSVAVDSATAIVARRGGV
VEYVDANRVVIRVHDDEATAGEVGVDIYNLVKFTRSNQSTNINQRPAVKA
GDVLQRGDLVADGASTDLGELALGQNMTIAFMPWNGYNYEDSILISEKVA
ADDRYTSIHIEELNVVARDTKLGAEDITRDIPNLSERMQNRLDESGIVYI
GAEVEAGDVLVGKVTPKGETQLTPEEKLLRAIFGEKASDVKDTSLRMPTG
MSGTVIDVQVFTREGIQRDKRAQSIIDSELKRYRLDLNDQLRIFDNDAFD
RIERMIVGQKANGGPMKLAKGSEITTEYLAGLPSRHDWFDIRLTDEDLAK
QLELIKLSLQQKREEADELYEIKKKKLTQGDELQPGVQKMVKVFIAIKRR
LQAGDKMAGRHGNKGVVSRILPVEDMPYMADGRPVDIVLNPLGVPSRMNI
GQILEVHLGWAAKGIGERIDRMLKERRKAGELREFLNKLYNGSGKKEDLD
SLTDEEIIELASNLRKGASFASPVFDGAKESEIREMLNLAYPSEDPEVEK
LGFNDSKTQITLYDGRSGEAFDRKVTVGVMHYLKLHHLVDEKMHARSTGP
YSLVTQQPLGGKAQFGGQRFGEMEVWALEAYGAAYTLQEMLTVKSDDVNG
RTKMYENIVKGEHKIDAGMPESFNVLVKEIRSLGLDIDLERY
```

## Alineamiento Local Básico

Usa las secuencias generadas en los pasos anteriores para realizar dos búsquedas independientes:

[BLASTN](https://blast.ncbi.nlm.nih.gov/Blast.cgi?PROGRAM=blastn&PAGE_TYPE=BlastSearch&LINK_LOC=blasthome), comparando la secuencia de ADN contra bases de datos de nucleótidos para identificar coincidencias genómicas exactas o muy próximas (**core_nt** - Core nucleotide database).

[BLASTP](https://blast.ncbi.nlm.nih.gov/Blast.cgi?PROGRAM=blastp&PAGE_TYPE=BlastSearch&LINK_LOC=blasthome), utilizando la secuencia proteica deducida para evaluar similitud a nivel de aminoácidos, detectar homologías funcionales y confirmar la identidad de la proteína (**nr** - Non-redundant protein sequences).

Salidas de este paso son:
```{admonition} Confirmacion de secuencias selecionadas
Ambas la nucleotídica y la proteica se utilizaran como determinadas previamente.
```
```{admonition} Selección del identificador de acceso
DNA-directed RNA polymerase subunit beta - Neisseria gonorrhoeae - [HFC4254246.1](https://www.ncbi.nlm.nih.gov/protein/HFC4254246.1?report=gpwithparts&log$=seqview)
```

## Busqueda de secuencias similares
Después de confirmar la identidad de la secuencia, se llevó a cabo una búsqueda sistemática que abarcó niveles filogenéticos progresivamente más amplios —desde especies del mismo género hasta representantes de otros órdenes, clases e incluso reinos— con el objetivo de seleccionar organismos que permitieran evaluar el grado de conservación evolutiva. Esta estrategia asegura que la comparación no se limite a linajes estrechamente emparentados, sino que explore también divergencias profundas, proporcionando un contexto más completo para interpretar patrones de similitud, variación y preservación funcional de la proteína.

Selecionados han sido siguientes organismos:
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Neisseriales; Neisseriaceae - [Neisseria meningitidis](https://www.ncbi.nlm.nih.gov/protein/WP_015815968.1?report=genbank&log$=prottop&blast_rank=2&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Neisseriales; Neisseriaceae - [Neisseria sicca](https://www.ncbi.nlm.nih.gov/protein/VTX67897.1?report=genbank&log$=prottop&blast_rank=3&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Neisseriales; Neisseriaceae - [Vitreoscilla stercoraria](https://www.ncbi.nlm.nih.gov/protein/UOO92256.1?report=genbank&log$=prottop&blast_rank=6&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Neisseriales; Aquaspirillaceae - [Laribacter hongkongensis](https://www.ncbi.nlm.nih.gov/protein/WP_239900747.1?report=genbank&log$=prottop&blast_rank=4&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Neisseriales; Chromobacteriaceae - [Chromobacterium violaceum](https://www.ncbi.nlm.nih.gov/protein/STB69939.1?report=genbank&log$=prottop&blast_rank=5&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Rhodocyclales; Rhodocyclaceae - [Rhodocyclus purpureus](https://www.ncbi.nlm.nih.gov/protein/WP_201213287.1?report=genbank&log$=prottop&blast_rank=7&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Betaproteobacteria; Burkholderiales; Sphaerotilaceae - [Rubrivivax benzoatilyticus](https://www.ncbi.nlm.nih.gov/protein/WP_009855884.1?report=genbank&log$=prottop&blast_rank=8&RID=)
1. Bacteria; Pseudomonadati; Pseudomonadota; Gammaproteobacteria; Aeromonadales; Aeromonadaceae - [Aeromonas allosaccharophila](https://www.ncbi.nlm.nih.gov/protein/WDO02313.1?report=genbank&log$=prottop&blast_rank=9&RID=)

```{admonition} Seleccion filogenetica (codigos de accesso)
:class: dropdown
:name: phylogenetic-search-list
HFC4254246.1<br />
WP_015815968.1<br />
VTX67897.1<br />
UOO92256.1<br />
WP_239900747.1<br />
STB69939.1<br />
WP_201213287.1<br />
WP_009855884.1<br />
WDO02313.1
```

## Multi-alineamiento - COBALT
Con la herramienta [COBALT](https://www.ncbi.nlm.nih.gov/tools/cobalt/cobalt.cgi) y la lista de especies seleccionadas a partir de la búsqueda filogenética, llevamos a cabo un alineamiento múltiple para comparar las secuencias de RpoB entre organismos pertenecientes a distintos niveles evolutivos. Este procedimiento permite identificar patrones de conservación, variación específica por linaje y regiones estructurales clave compartidas entre especies, proporcionando un marco comparativo robusto para interpretar la evolución funcional de la proteína.

Salidas de este paso son:
```{admonition} Secuencias multi-alineadas
En formato FASTA [COBALT_multi-alignment.aln](../data/COBALT_multi-alignment.aln)
```
```{admonition} Detalle de conservacion de COBALT
En formato HTML :
* [COBALT_expanded_multi-alignment_2bit.html](../data/COBALT_expanded_multi-alignment_2bit.html)
* [COBALT_expanded_multi-alignment_3bit.html](../data/COBALT_expanded_multi-alignment_3bit.html)
```

## Geometria 3D
Asumiendo, como aproximación, que la especie evolutivamente más distante acumulará un mayor número de diferencias estructurales, se compararon los modelos tridimensionales de Neisseria gonorrhoeae y Aeromonas allosaccharophila. Los modelos predichos con AlphaFold se analizaron posteriormente en PyMOL para evaluar cambios en la conformación global, variaciones en dominios y posibles desviaciones en regiones periféricas. Esta comparación permite identificar qué modificaciones estructurales emergen con la distancia filogenética y hasta qué punto se mantiene estable el núcleo funcional de la subunidad β.

## Secuancia Segundaria
A partir del modelo tridimensional de Neisseria gonorrhoeae generado con AlphaFold, extraemos la predicción de estructura secundaria —hélices α, hojas β y regiones coil— y la convertimos en una secuencia lineal de estados estructurales (“SS sequence”). Esta secuencia se genera en PyMOL haciendo corresponder cada residuo de la proteína con su asignación estructural, de modo que quede perfectamente alineada con la secuencia de aminoácidos. El resultado permite integrar la información estructural con los análisis de conservación y los alineamientos, facilitando la comparación entre especies y la identificación de regiones rígidas o flexibles a lo largo de la proteína.

Abre PyMOL y ejecuta:
```
load ../data/PYMOL_afm_neisseria_gonorrhoeae.pdb


show cartoon
color red, ss h
color yellow, ss s
color green, ss and not (ss h or ss s)

run functions.py

export_seq_ss_from_sssel all, ../data/PYMOL_rpoB_cobalt.fasta
```

Salidas de este paso son:
```{admonition} Secuencia de estructura secundaria
En formato FASTA [PYMOL_rpoB_cobalt.fasta](../data/PYMOL_rpoB_cobalt.fasta)
```

## Alinear la secuencia de estructura secundaria
El siguiente paso consiste en alinear la secuencia de estructura secundaria derivada del modelo de N. gonorrhoeae con el alineamiento múltiple generado por BLAST. Este alineamiento combinado permite superponer la información estructural (hélices, hojas y coils) sobre las regiones conservadas y variables de la proteína en diferentes especies. De este modo es posible identificar si los cambios evolutivos se concentran en loops expuestos, en límites de dominios o en elementos estructurales bien definidos, lo que facilita una interpretación más completa del patrón de conservación funcional.

Ejecuta desde Bash/Shell:
```python
python -c "
from functions import extract_seq; \
from functions import apply_gaps_expand; \
seq = extract_seq('../data/COBALT_multi-alignment.aln', 'HFC4254246.1'); \
print(seq); \
mod = 'CCCCHHHHHCCCCCCCCCCCCCCCCCCHHHHHHHHHHHHCCCCCHHHCCCCCHHHHHHHHCCCCCCCCCSSSSSSSSSSCCCCCCHHHHHHHCCCCSSSSSSSSSSSSSCCCCCCCCCSSSSSSSSSSSSSSCCCCCCCSSSCCSSSSSCSSSSSCCSSSSSSCCCCCCCCCCCCSSSSSSCCCCCCSSSSSSCCSSSSSSSCCCCCCCHHHHHHHHCCCHHHHHHHHCCSSSSSSCCCCSSSSCCHHHHCSSSSCCCCCCCCCCCCCCCSSSSCHHHHHHHHHHCCCSSSSCHHHHCSSSSCCCCCCCCCCCCCCCCSSSSCHHHHHHHHHHCCCSSSSSCCCCCCCCCHHHHHHHHCCCCCHHHHHHHHHHHHCCCCCCCHHHHHHHHHHHHHCCCCCCCCHHHHHHHHHHHHCCCCCHHHHHCHHHHHHHHHHCCHHHCCCCCCCHHHHHHHHHHHHHHHHCCCCCCCCCCHHHSSSSCHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHCCCHHHHCCHHHHHHHHHHHHHHCCCSSSCCCCCHHHHHHHHHSSSCCCCCCCCCCCCCHHHHCCCHHHCCCCCCCCCCCCCCCCCSSSCCCCCSSSCCSSSSSSSSCCCCCCCCCCSSSSSCCCHHHCCCCCCCCCCCCCCCCCCCCSSSSSCCSSSSSCHHHCCCCCCCCCCCCCHHHHHCCCHHHCCHHHHHHHHHHHHHCCCCCCCCCCCCCCCHHHHHHHHHCCCCCCCCCSSSSSSSCCSSSSSSCCCCCCCCCCCSSSSSCCCCSSSCCSSSSCCCCCCCCSSSSCCCCCCCCCCCCCCCCCCCCSSSSSSSSCCCCCCCCCCSSSSHHHHHHCCCCSSSSSSSSSSSSCCCCCCCCCCCCCCCCCHHHHHHCCCCCCCCCSSSSCCCCCCCCCSSSCCCCCCCHHHHHHHHHHCCCCCCSSSCCCCCCCCCCSSSSSSSSSSCCCCCCCHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHCSSSSCCCCCCCCCSSSSCHHHHHHCCCHHHHHHCCCCCHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHCCCCCCCCCSSSSSSSSSSSSCCCCSSSSSCCCCCSSSSCSSSCHHHCCCCCCCCCCCSSSCHHHHHHHCCHHHHHHHHHHHHHHHHHHHHHHHHHHCCCHHHHHHHHHHHHHCCCCCCCHHHCCHHHHHHHHHHHHCCCCCCCCCCCCCCHHHHHHHHHHHCCCCCHHHHHHCCCCCCCCCCCCCCCCCCCCCCCCCSSSSSSSSCCCCHHHHCCCCCCCCCCCCCCCCCCCCCCCCCCCCCHHHHHHHHHHCCHHHHHHHHCCCCCCHHHHHHHHHHHHHCCCCCCCCCCHHHHHHHHHHHHHCCCCCCCCC'
mod = apply_gaps_expand(seq, mod); \
print(mod)
with open('SS_aligned_ss_seq.fasta', 'w') as f:
    f.write(f'>SECONDARY_STRUCTURE\n{mod}')
"
```

Salidas de este paso son:
```{admonition} Secuencia de estructura secundaria alineada
En formato FASTA [SS_aligned_ss_seq.fasta](../data/SS_aligned_ss_seq.fasta)
```

## Dominios Proteicos
Como paso final, se analiza la secuencia proteica mediante [PROSITE](https://prosite.expasy.org/) con el fin de identificar motivos y dominios funcionales característicos de RpoB. A partir de esta anotación se construye una secuencia de dominios que asigna, residuo a residuo, el dominio al que pertenece cada tramo de la proteína, proporcionando una visión lineal y segmentada de su organización estructural. Esta información se integra después con los resultados del alineamiento múltiple obtenido con COBALT, la secuencia de estructura secundaria generada en PyMOL y la anotación exhaustiva de dominios ofrecida por [InterPro](https://www.ebi.ac.uk/interpro/). La combinación de estas tres fuentes (evolutiva, estructural y funcional) permite establecer de manera precisa la correspondencia entre regiones conservadas, elementos estructurales y dominios definidos, facilitando así una interpretación más completa de la arquitectura y evolución de la subunidad β de la ARN polimerasa.

1. Con el filtro *“Exclude motifs with a high probability of occurrence from the scan”* se obtuvo un único resultado: **[PS01166](https://prosite.expasy.org/cgi-bin/prosite/nicedoc.pl?PS01166)**, cuyo motivo es `GDKMAGRHGNKGV`. Este motivo aparece conservado en todas las especies pertenecientes a la clase **Betaproteobacteria**, lo que respalda su papel funcional estable dentro de la subunidad β de la ARN polimerasa.
2. A continuación, la **secuencia proteica de interes** se analizó en **InterPro**, identificándose los dominios proteicos asociados a RpoB a partir de anotaciones estructurales y funcionales integradas en la base de datos.
3. A partir de los resultados de InterPro se extrajeron los **siete dominios PFAM** correspondientes a la subunidad β. Cada dominio se alineó con el resto de las secuencias analizadas para evaluar su grado de conservación, variabilidad y correspondencia con las regiones identificadas mediante COBALT y la estructura secundaria predicha.

Ejecuta desde Bash/Shell:
```bash
python -c "
from functions import extract_seq; \
from functions import build_domain_sequence_numbered; \
from functions import apply_gaps_expand; \
length = 1392; \
ranges = [ \
 (27,154), \
 (155,236), \
 (237,447), \
 (482,526), \
 (540,607), \
 (618,683), \
 (744,1314) \
]; \
prot_seq = build_domain_sequence_numbered(length, ranges, char_bg='-'); \
print(prot_seq); \
ref_seq = extract_seq('COBALT_multi-alignment.aln', 'HFC4254246.1'); \
print(ref_seq); \
mod_prot_seq = apply_gaps_expand(ref_seq, prot_seq); \
print(mod_prot_seq)
with open('PROTDOM_mod_prot_seq.fasta', 'w') as f:
 f.write(f'>PROTEIN_DOMAINS\n{mod_prot_seq}')
"
```

Salidas de este paso son:
```{admonition} Secuencia de dominios proteicos alineada
En formato FASTA [PROTDOM_mod_prot_seq.fasta](../data/PROTDOM_mod_prot_seq.fasta)
```

## Analisis de Conservacion Comparativa
En Jalview se importan simultáneamente las secuencias obtenidas del alineamiento múltiple junto con la secuencia de estructura secundaria y la secuencia de dominios proteicos previamente generadas. Al estar todas ellas alineadas posición a posición, la herramienta permite inspeccionar cómo se distribuyen los elementos estructurales y funcionales sobre las regiones conservadas y variables de la proteína. Esto facilita detectar correspondencias entre motivos estructurales, límites de dominios y patrones evolutivos, proporcionando una visión integrada de la conservación y de la organización modular de la subunidad β.
