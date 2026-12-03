---
title: Hindsight
---

# Hindsight

Hindsight est la mémoire long terme de l'agent dans Narragora. Le serveur du poste porte une banque mémoire par profil, celle du profil à son installation, celles des enquêtes à leur création. La page descriptive du service vit dans la section Logiciels : [Hindsight](../../../../services-locaux/hindsight.md). Le gestuel de gestion du service — le serveur, sa base, les banques — vit dans la référence Hindsight de la skill [Gérer la stack](gerer-la-stack.md), cette page l'embarque.

<div class="step-tools" markdown>
<span class="tool-tag">Hindsight</span>
</div>

## Le skill réel

Le fichier réel vit dans le dépôt, importé avec le profil, il est la source unique de cette page :

`````text
--8<-- "../../Hermes Agent/profil-narragora/skills/gerer-la-stack/references/hindsight.md"
`````

Le rôle du professionnel dans la skill : fournir la clé du LLM qui sert Hindsight et valider les ports retenus. L'agent déploie la base puis le serveur, crée les banques mémoires et branche le profil. Le détail du service vit dans [Hindsight](../../../../services-locaux/hindsight.md).

La page du profil qui déploie cette skill : [SOUL.md du profil Narragora](../../soul.md). La skill suivante : [Crawl4AI](crawl4ai.md).
