---
title: Hindsight
---

# Hindsight

Hindsight est la mémoire long terme de l'agent dans Narragora. Le serveur du poste porte une seule banque mémoire, `hermes-narragora`, créée à l'installation du profil unique, gardée pour la vie du poste. La page descriptive du service vit dans la section Logiciels : [Hindsight](../../../../services-locaux/hindsight.md). Le gestuel de gestion du service — le serveur, sa base, les banques — vit dans la référence Hindsight de la skill [Gérer la stack](gerer-la-stack.md), cette page l'embarque.

<div class="step-tools" markdown>
<span class="tool-tag">Hindsight</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/gerer-la-stack/references/hindsight.md"
`````

Le rôle du professionnel dans la skill : fournir la clé du LLM qui sert Hindsight et valider les ports retenus. L'agent déploie la base puis le serveur, crée la banque mémoire unique du poste et branche le profil. Le détail du service vit dans [Hindsight](../../../../services-locaux/hindsight.md).

La page du profil qui déploie cette skill : [SOUL.md du profil Narragora](../../soul.md). La skill suivante : [Crawl4AI](crawl4ai.md).
