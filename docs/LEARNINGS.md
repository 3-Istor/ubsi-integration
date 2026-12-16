# Learnings

Format : date · ce qui s'est passé · la règle qui l'aurait évité · automatisé ?

- 2026-12-16 · La transcription brute donnait « référencier », « 7K », « Octa », « Apg », « socle d'Actalake… WS ». · Toujours relire les noms propres d'un transcript et re-transcrire les passages douteux avec un lexique du domaine. · Oui : `tools/retranscribe_clips.py`.
- 2026-12-16 · Re-transcrire avec un lexique qui contient des noms de marques peut **inventer** un nom (le lexique a fait apparaître « Dalloz » sur un passage inaudible). · Marquer `[?]` et ne garder que ce que les deux passes confirment. · Non.
- 2026-12-16 · « Prendre le CPQ de Salesforce » n'est plus possible tel quel pour un nouveau client (Salesforce CPQ end of sale, successeur Revenue Cloud). · Vérifier l'état actuel d'un produit avant de le mettre dans une cible. · Non (règle dans AGENTS.md).
- 2026-12-16 · Premier passage du harnais : 0 erreur mais 68 warnings, 33 flux sans pattern. · Un flux sans pattern n'est pas défendable à l'oral. · Oui : W1, et test `test_every_target_flow_has_pattern`.
