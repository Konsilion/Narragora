---
title: Thésaurus de Narragora
---

# Thésaurus de Narragora

Le thésaurus est le **fichier de données** des types de Narragora. Tandis que le [pont ontologique](pont-ontologies.md) déclare la structure (classes et propriétés), le thésaurus répond à la question « quels types existent et comment s'organisent-ils ». Il ne vit jamais dans les imports du pont, il est chargé à côté de lui dans Protégé (File → Add).

Un seul fichier, `thesaurus-narragora.ttl` (ABox), trois arbres de termes. Chaque terme est un `crm:E55_Type` relié au suivant par `crm:P127_has_broader_term`, du terme étroit vers le terme générique.

- **Role** : les rôles des acteurs d'un récit (Participant, Organisateur, Scribe, Expert…), types des individus `Role` de la NOnt saisis par `crm:P2_has_type`.
- **Type d'inscription** : le genre des inscriptions (article de revue, carte, texte de loi…), valeurs possibles de `crm:P42_assigned`, le niveau « inscription normative » compris. Les types sont issus des types de documents renseignables dans [Zotero](../services-en-ligne/zotero.md), qui a servi de source d'inspiration pour alimenter ce champ du thésaurus.
- **Valeur de confiance** : les valeurs de confiance d'une croyance (I2 Belief), confiance haute, incertain, nié.

L'application ci-dessous est générée depuis le fichier Turtle. Chaque terme se déplie pour révéler ses termes étroits, un terme avec un descriptif l'affiche sous son intitulé.

<div class="graph-frame">
<iframe src="../../../assets/apps/thesaurus_html/thesaurus.html" title="Thésaurus de Narragora, arbres de termes E55" loading="lazy"></iframe>
</div>

!!! note "Régénérer le rendu"

    Après une évolution du thésaurus, relancer le script (interpréteur Python muni de `rdflib`) et reconstruire le site :

    ```
    cd docs/assets/apps/thesaurus_html
    python3 thesaurus_to_html.py
    cd ../../../..
    zensical build --strict
    ```

!!! note "Pour aller plus loin"

    [Le pont et les ontologies](pont-ontologies.md) : le fichier d'assemblage, le CIDOC CRM 7.1.3 et ses extensions.
