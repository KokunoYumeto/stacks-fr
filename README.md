# Le Stacks Project en français

Traduction française complète du [Stacks Project](https://stacks.math.columbia.edu/), l'ouvrage de référence libre sur les
champs algébriques et la géométrie algébrique qu'ils demandent : 116 chapitres, un index et la bibliographie,
8 424 pages. Elle suit la révision
[`c304430680`](https://github.com/stacks/stacks-project/tree/c304430680067bbf297f5de395d173e0d2e42e3a) du 17 décembre 2026.

**[Lire le livre (PDF)](https://github.com/KokunoYumeto/stacks-fr/releases/download/fr-2026.12.23-c304430-r1/01_stacks_project_francais_116.pdf)** ·
[édition du 23 décembre 2026](https://github.com/KokunoYumeto/stacks-fr/releases/tag/fr-2026.12.23-c304430-r1) ·
[sources des chapitres](editions/2026-12-23-c304430/chapters/)

La traduction est faite par IA ; les modèles et leurs réglages sont nommés plus bas. En cas de doute, l'original anglais fait
foi. Les erreurs peuvent être signalées dans les [issues](https://github.com/KokunoYumeto/stacks-fr/issues).

## Ce que contient l'édition du 23 décembre 2026

- Du 8 au 17 décembre 2026, le Stacks Project a corrigé 74 chapitres, presque toujours pour des raisons mathématiques.
  Chacune de ces corrections figure ici à la même place : 854 passages modifiés, 202 nouveaux, 89 retirés
  ([liste](editions/2026-12-23-c304430/changements_2026-12.tsv)).
- Les chapitres « Morphismes de schémas » et « Cohomologie des faisceaux » ont été comparés phrase par phrase avec
  l'anglais et corrigés. Dans les autres, les erreurs de sens rencontrées en chemin ont été corrigées ; toutes leurs
  phrases n'ont pas été relues.
- Les noms de chapitres dans les renvois et les mots restés en anglais, formules comprises, sont traduits. Treize renvois
  dont le chapitre et la cible ne s'accordent pas dans l'anglais mènent au bon endroit ([liste](editions/2026-12-23-c304430/renvois_corriges.tsv)).
- Deux annexes sont nouvelles, juste avant la bibliographie : un glossaire de 333 termes, chacun avec l'étiquette de sa
  définition et, pour la plupart, les textes français d'où il vient (EGA, SGA et d'autres), puis les notations et
  conventions du livre. Les termes du livre ont été revus d'après ce glossaire : environ 430 passages avaient un mot faux,
  ou un second mot pour la même chose.
- Une page au début du livre donne l'historique du texte.

Le PDF a été compilé sans erreur ; toutes les références et citations sont résolues, aucun caractère ne manque et rien ne sort
de la page. Les 154 lignes qui dépassent la marge de plus de 30 points ont été regardées : tout y reste visible.

## Télécharger

| Fichier | |
|---|---|
| [01_stacks_project_francais_116.pdf](https://github.com/KokunoYumeto/stacks-fr/releases/download/fr-2026.12.23-c304430-r1/01_stacks_project_francais_116.pdf) | le livre |
| [02_stacks_project_francais_116.tex](https://github.com/KokunoYumeto/stacks-fr/releases/download/fr-2026.12.23-c304430-r1/02_stacks_project_francais_116.tex) | le livre entier dans un fichier LaTeX |
| [03_stacks_project_francais_sources.zip](https://github.com/KokunoYumeto/stacks-fr/releases/download/fr-2026.12.23-c304430-r1/03_stacks_project_francais_sources.zip) | les chapitres, le cadre et l'outil d'assemblage |
| [04_changements_2026-12.tsv](https://github.com/KokunoYumeto/stacks-fr/releases/download/fr-2026.12.23-c304430-r1/04_changements_2026-12.tsv) | les passages changés en décembre 2026 |
| [07_EMPREINTES_SHA256.txt](https://github.com/KokunoYumeto/stacks-fr/releases/download/fr-2026.12.23-c304430-r1/07_EMPREINTES_SHA256.txt) | les empreintes des fichiers |

Pour compiler : [COMPILATION.md](editions/2026-12-23-c304430/COMPILATION.md). Pour traduire à partir de ce texte, partez des fichiers de
[chapters/](editions/2026-12-23-c304430/chapters/) : les formules, les étiquettes et les renvois sont ceux de l'original.

## Lire en ligne

Le [lecteur en cinq langues](https://kokunoyumeto.github.io/stacks-reader/) présente le Stacks Project en anglais, français,
chinois, japonais et coréen, avec les étiquettes de l'original. Depuis le 23 décembre 2026 il
montre le texte de cette édition (révision `c304430680` du 17 décembre 2026).

## Éditions précédentes

- [30 septembre 2026](https://github.com/KokunoYumeto/stacks-fr/releases/tag/fr-2026.09.30-faithful116-r1), d'après la révision `a04446e57e` du 28 juillet 2026 ;
  [sources et dossier de restauration](editions/2026-09-30-faithful116/),
  [lecture en ligne](https://kokunoyumeto.github.io/stacks-zh-hans-cn/fr/index.html).
- [21 septembre 2026](https://github.com/KokunoYumeto/stacks-fr/releases/tag/fr-2026.09.21-complete116-r1), avec des modifications éditoriales ;
  [sources](editions/2026-09-21-complete116/),
  [lecture en ligne](https://kokunoyumeto.github.io/stacks-zh-hans-cn/fr-edition-editoriale-20260921/index.html).

## Sources et crédits

- Le [Stacks Project](https://stacks.math.columbia.edu/) : Aise Johan de Jong et les personnes nommées dans
  [CONTRIBUTORS](editions/2026-12-23-c304430/CONTRIBUTORS).
- Première traduction, septembre 2026 : OpenAI Codex, GPT-5.6 Sol, effort de raisonnement ultra. Retour au texte officiel,
  30 septembre 2026 : OpenAI Codex, GPT-6.1 Sol, effort ultra.
- Édition du 23 décembre 2026 : traduction des passages nouveaux, corrections et seconde lecture par Claude Opus 5.6
  (Anthropic), effort high ; méthode, assemblage et contrôles par Claude Opus 5.6, effort max.
- Les autres traductions : [chinois](https://github.com/KokunoYumeto/stacks-zh-hans-cn),
  [japonais](https://github.com/KokunoYumeto/stacks-ja-jp), [coréen](https://github.com/KokunoYumeto/stacks-ko-kr).
- Les corrections que nous proposons au Stacks Project se trouvent dans un
  [dépôt séparé](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts) ; elles ne sont pas dans cette
  traduction.

Cette traduction est indépendante ; les auteurs du Stacks Project ne l'ont ni commandée ni approuvée.

## Licence

GNU Free Documentation License, version 1.2 ou ultérieure, comme l'original : [COPYING](COPYING).
