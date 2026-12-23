# Compiler le livre

Le fichier `stacks_fr_116.tex` contient tout le livre : les 116 chapitres, l'index, les deux annexes et la bibliographie. Il a besoin de
deux fichiers voisins, `stacks-project-book.cls` et `my.bib`, et d'une distribution TeX ordinaire (AMS, Babel avec le
français, Latin Modern, `xy`, `multicol`, `longtable`, `graphicx`, `verbatim`, `hyperref`).

```text
pdflatex stacks_fr_116.tex
bibtex stacks_fr_116
pdflatex stacks_fr_116.tex
pdflatex stacks_fr_116.tex
pdflatex stacks_fr_116.tex
```

Une passe dure une à deux minutes sur un ordinateur récent. La commande `latexmk -norc -r tools/latexmkrc.pl -pdf
-bibtex stacks_fr_116.tex` fait la même chose.

Le livre s'assemble à partir des chapitres du dossier `chapters/` avec Python 3 :

```text
python tools/assembler.py
```

Le programme vérifie d'abord l'empreinte de chaque chapitre (`manifests/SOURCES.json`). Pour changer un chapitre,
modifiez-le et mettez son empreinte à jour dans ce fichier.
