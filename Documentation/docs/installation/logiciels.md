# Outils & usages, quand installer quoi

Aide-mémoire du poste installé. La page suit l'ordre du [parcours d'installation](prerequis.md#le-parcours-dinstallation) et ne porte qu'une chose par outil : **comment il est installé et câblé**. Le rôle de chaque outil dans Narragora vit dans [la logique logicielle](../dispositif/logique-systeme/logique-systeme.md), son fonctionnement détaillé dans les pages de [Ressources](../ressources/services-locaux/docker-compose/narragora.md), à quel moment il intervient et qui le pilote dans [le tutoriel](../tutoriel/mener-vague-enquete.md).

## Hermes Desktop

### Hermes Agent

Le harness s'installe par [Hermes Desktop](hermes.md). Il est configuré par **deux profils** de Narragora (le [profil Enquête](../ressources/hermes-agent/profils-enquete/soul.md) et le [profil Narragora](../ressources/hermes-agent/profil-narragora/soul.md)), aucun réglage n'est à faire en dehors de ces deux profils.

## Docker compose – Services locaux

Les trois services tournent dans la [stack Docker compose](../ressources/services-locaux/docker-compose/narragora.md), déployée par le profil Narragora à l'installation, aucune intervention humaine. Leur rôle respectif vit dans [la logique logicielle](../dispositif/logique-systeme/logique-systeme.md#2-les-services-locaux), leur fonctionnement détaillé dans les pages de [Ressources](../ressources/services-locaux/lightrag.md).

## Services en ligne

Chaque service se branche par sa clé API, créée à l'étape des [comptes et clés](prerequis.md#comptes-et-cles-a-creer). Leur rôle respectif vit dans [la logique logicielle](../dispositif/logique-systeme/logique-systeme.md#3-les-services-en-ligne), leur fonctionnement détaillé dans les pages de [Ressources](../ressources/services-en-ligne/fournisseur-llm.md).

## Les scripts d'une vague d'enquête

Les trois scripts ne s'installent pas : ils sont portés par le dépôt officiel cloné à l'étape 3 du parcours. Leur rôle respectif vit dans [la logique logicielle](../dispositif/logique-systeme/logique-systeme.md#2-les-services-locaux), leur fonctionnement détaillé dans la skill [Piloter Kumu](../ressources/hermes-agent/profils-enquete/skills/enquete-kumu.md).

---

!!! success "Installation terminée"

    Votre poste est installé, câblé et vérifié. Tous les prérequis sont réunis, les services locaux déployés, les clés des services en ligne branchées dans le `.env` de Hermes. Il n'y a plus rien à installer. La suite appartient aux enquêtes : leur création vit dans [Gérer les profils Enquête](../../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md), leur initialisation dans [Initialiser l'enquête](../../ressources/hermes-agent/profils-enquete/skills/enquete-initialisation.md).

    Passez au [tutoriel](../tutoriel/mener-vague-enquete.md) pour une première vague d'enquête complète.
