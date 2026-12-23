# Le Stacks Project en français, édition du 23 décembre 2026

Traduction française des 116 chapitres du [Stacks Project](https://stacks.math.columbia.edu/), d'après la révision
[`c304430680`](https://github.com/stacks/stacks-project/tree/c304430680067bbf297f5de395d173e0d2e42e3a) du
17 décembre 2026. La traduction est faite par IA (modèles et réglages ci-dessous). En cas de doute, l'original anglais fait
foi ; chaque énoncé y porte une étiquette permanente (« tag »).

## Ce qui a changé

- Du 8 au 17 décembre 2026, le Stacks Project a corrigé 74 chapitres. Chaque correction est traduite et mise à la même
  place : 854 passages modifiés, 202 nouveaux, 89 retirés. [La liste](changements_2026-12.tsv) donne, pour chacun, le
  chapitre, l'énoncé, l'étiquette et les deux états du texte anglais.
- Les chapitres « Morphismes de schémas » et « Cohomologie des faisceaux » ont été comparés phrase par phrase avec
  l'anglais et corrigés. Ailleurs, les erreurs de sens rencontrées en chemin ont été corrigées ; les autres phrases
  anciennes n'ont pas été relues une à une.
- Les noms de chapitres dans les renvois et les mots restés en anglais, y compris dans les formules, sont traduits.
- Deux annexes sont nouvelles, juste avant la bibliographie : un glossaire de 333 termes, chacun avec l'étiquette de sa
  définition et, pour la plupart, les textes français d'où il vient (EGA, SGA et d'autres), puis les notations et
  conventions du livre. Les termes du livre ont été revus d'après ce glossaire : environ 430 passages avaient un mot faux,
  ou un second mot pour la même chose.
- [Treize renvois](renvois_corriges.tsv) dont le chapitre et la cible ne s'accordent pas dans l'anglais mènent ici au bon
  endroit. Pour le reste, le contenu mathématique est celui de l'original, erreurs éventuelles comprises.

## Fichiers

| Fichier | Contenu |
|---|---|
| `chapters/` | les 116 chapitres en LaTeX |
| `chapters.tex`, `preamble.tex`, `stacks-project-book.cls`, `my.bib`, `front/` | le cadre du livre, la bibliographie et l'historique |
| `annexes/` | le glossaire et les notations ; `TERMES.tsv` contient le glossaire en tableau |
| `tools/assembler.py`, `manifests/SOURCES.json` | l'assemblage du livre à partir des chapitres |
| `COMPILATION.md` | comment produire le PDF |
| `changements_2026-12.tsv`, `renvois_corriges.tsv` | les deux listes citées plus haut |
| `CONTRIBUTORS`, `COPYING` | les auteurs du Stacks Project et la licence |

Pour adapter le texte ou en tirer une traduction dans une autre langue, partez des fichiers de `chapters/` : les formules,
les étiquettes et les renvois y sont ceux de l'original, seul le texte entre eux est à traduire.

## Crédits

- Le Stacks Project : Aise Johan de Jong et les personnes nommées dans [CONTRIBUTORS](CONTRIBUTORS).
- Première traduction, septembre 2026 : OpenAI Codex, GPT-5.6 Sol, effort de raisonnement ultra. Retour au texte officiel,
  30 septembre 2026 : OpenAI Codex, GPT-6.1 Sol, effort ultra.
- Édition du 23 décembre 2026 : traduction des passages nouveaux, corrections et seconde lecture par Claude Opus 5.6
  (Anthropic), effort high ; méthode, assemblage et contrôles par Claude Opus 5.6, effort max.

Licence : GNU Free Documentation License, version 1.2 ou ultérieure, comme l'original. Cette traduction est indépendante ;
les auteurs du Stacks Project ne l'ont ni commandée ni approuvée.
