# Installer Hermes Desktop

Narragora s'utilise via **Hermes Desktop**, l'application graphique officielle de Hermes Agent. Le paquet Desktop **embarque l'agent complet** (même moteur, même configuration, mêmes sessions et compétences que l'interface en ligne de commande) ainsi que Python et les dépendances. Rien d'autre à installer.

Les instructions sont tirées de la [documentation officielle](https://hermes-agent.nousresearch.com/docs/getting-started/installation){: target="_blank"}. En cas de divergence, la documentation officielle fait foi.

## 1. Installer l'application

Téléchargez le paquet correspondant à votre plateforme depuis le [site officiel](https://hermes-agent.nousresearch.com/){: target="_blank"} :

=== "Windows"

    Installez depuis le Microsoft Store, ou ouvrez le fichier `.appinstaller` avec Windows App Installer (MSIX signé, nécessite **Windows 11 22H2 ou plus récent**). Sur Windows 10 ou Windows 11 antérieur à 22H2, passez par l'installateur source `install.ps1` ou WSL2 (voir la documentation officielle).

=== "macOS"

    Ouvrez le DMG, puis copiez `Hermes.app` dans Applications.

    !!! warning "macOS : Apple Silicon uniquement"

        L'application Desktop ne supporte que les Mac **Apple Silicon** (arm64). Les Mac Intel (x86_64) ne sont pas une plateforme supportée pour le Desktop.

=== "Linux / WSL2"

    Il n'existe pas de paquet Desktop pour Linux. L'installation officielle passe par le script en ligne de commande, puis l'application graphique s'installe avec `hermes desktop`.

    ```bash
    curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
    ```

    Puis rechargez votre shell et installez le Desktop :

    ```bash
    source ~/.bashrc  # ou: source ~/.zshrc
    hermes desktop
    ```

    !!! info "Linux : à savoir"

        - Le script a besoin de `git`, `curl`, `tar` et des utilitaires SHA-256.
        - Sur glibc Linux, le Node.js géré a besoin de `libatomic.so.1`. L'installateur installe le paquet de votre distribution (`libatomic1` sur apt/zypper, `gcc-libs` sur pacman), il peut demander votre mot de passe sudo une seule fois.
        - L'installation atterrit dans `~/.hermes/hermes-agent/`, le lanceur dans `~/.local/bin/hermes`, les données dans `~/.hermes/`.

!!! note "Ce que le paquet Desktop embarque"

    Les paquets Desktop contiennent l'agent, Python et les dépendances prêts à l'emploi, si bien que le premier lancement ne construit rien. L'accès aux fournisseurs de modèles et aux services externes (clés API) nécessite toujours le réseau.

!!! failure "Méthodes non supportées"

    La page officielle [Platform Support](https://hermes-agent.nousresearch.com/docs/getting-started/platform-support){: target="_blank"} liste comme **non supportées** les installations via `pip`/PyPI (`pip install hermes-agent`, `uv tool install`, etc.), via `brew`, ou via l'AUR. Utilisez uniquement les méthodes ci-dessus.

## 2. Configurer le modèle

Au premier lancement, choisissez le fournisseur et le modèle dans **Settings → Model → Main model**, puis cliquez sur **Apply**. Narragora utilise le modèle **zai-glm-5-3** comme modèle principal, servi par le fournisseur Mistral AI, au niveau de raisonnement high (le détail sur le [Fournisseur LLM](../ressources/services-en-ligne/fournisseur-llm.md)). Ce réglage se propage aux profils de Narragora à leur création, chaque installateur pouvant ensuite en régler un autre à la main.

??? note "En ligne de commande (installation Linux)"

    ```bash
    hermes model      # choisir le fournisseur et le modèle
    hermes setup      # ou l'assistant de configuration complet
    ```

## 3. Lancer l'installation de Narragora

L'installation est entièrement confiée à l'agent. Une fois Hermes Desktop installé (§1) et le modèle configuré (§2), collez le prompt ci-dessous dans une session de conversation. Le profil Narragora vit dans le dépôt officiel de Narragora (dossier `Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora/`, installable par la commande officielle `hermes profile install`, voir [Profil Narragora](../ressources/hermes-agent/profil-narragora/soul.md)) : l'agent clone le dépôt officiel dans `~/.narragora/officiel/narragora/`, importe le profil depuis ce clone, déploie les services locaux du poste et câble les clés, en s'appuyant sur les pages de la section [Services locaux](../ressources/services-locaux/docker-compose/narragora.md), où vit une seule fois le détail de ce que fait le profil à chaque étape.

```text title="Prompt de déploiement de Narragora"
Déploie Narragora, assistant IA de cartographie des controverses, en suivant la documentation à ta disposition (section Ressources de la documentation) : crée le dossier caché ~/.narragora/, clone le dépôt officiel de Narragora (https://github.com/Konsilion/Narragora) dans ~/.narragora/officiel/narragora/ si ce clone n'existe pas déjà, importe le profil Narragora depuis le dossier "Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora/" de ce clone (hermes profile install "Bases de connaissance/Documentation/docs/assets/hermes-agent/profil-narragora" --alias, lancé depuis la racine du clone), règle la clé agent.clarify_timeout à 0 dans le config du profil importé (le gestuel vit dans la page Hermes Desktop, le temps d'attente des questions), puis déploie la stack Docker racine du poste dans ~/.narragora/ (compose des services Hindsight, LightRAG Documentation, Qdrant, Crawl4AI, modèles officiels, à conserver dans ~/.narragora/, l'instance LightRAG montant le dossier "Bases de connaissance/Bibliotheque/RAG/" du clone, voir la page La stack Narragora), vérifie que l'API Hindsight répond sur le port retenu au déploiement (8888, ou le premier port libre suivant si un autre Hindsight occupe déjà le poste — les probes valent pour les ports retenus, la consigne vit dans la page La stack Narragora), l'API LightRAG sur 127.0.0.1:9621 et l'API Crawl4AI sur 127.0.0.1:11235, crée la banque mémoire Hindsight du profil Narragora (hermes-narragora, la consigne vit dans la page Hindsight, une banque par profil), et branche les clés des services en ligne (Brave Search, MinerU, Zotero, et le fournisseur LLM) dans le .env du profil Narragora. Demande-moi les clés et identifiants quand tu en as besoin, et déploie service après service en me rendant compte à chaque étape. Une fois la stack en place, propose-moi de créer une enquête (profil Enquête).
```

!!! tip "Une consigne, toute l'installation"

    Le prompt est auto-porteur, puisque le profil Narragora lit la documentation (section [Ressources](../ressources/services-locaux/docker-compose/narragora.md)), déploie et vérifie chaque service, et explique ce qu'il fait. Il couvre du même coup les étapes 3 à 6 du [parcours d'installation](prerequis.md#le-parcours-dinstallation), l'agent les enchaîne sans autre intervention de votre part que les clés demandées. L'installation manuelle reste possible de bout en bout, les mêmes pages décrivant chaque brique, pour l'humain qui préfère installer lui-même. La stack déployée, la suite appartient au profil Narragora, qui crée le profil Enquête de la nouvelle enquête : [Gérer les profils Enquête](../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md).

## 4. Régler le temps d'attente des questions

Hermes attend par défaut 90 secondes la réponse à une question de clarification posée à l'utilisateur, puis débloque le tour sans elle ([documentation officielle](https://hermes-agent.nousresearch.com/docs/user-guide/configuration){: target="_blank"}). Narragora règle cette attente à **illimité** sur chacun de ses profils : l'enquêteur choisit à son rythme, une question posée ne se referme jamais d'elle-même. La clé officielle `agent.clarify_timeout` vit dans le config du profil, la valeur `0` signifie illimité :

```bash
hermes -p <nom-du-profil> config set agent.clarify_timeout 0   # poser le réglage
hermes -p <nom-du-profil> config get agent.clarify_timeout    # le vérifier
```

Le réglage se pose à la création de chaque profil : au déploiement pour le profil Narragora, à la création du profil Enquête de chaque enquête (voir [Gérer les profils Enquête](../ressources/hermes-agent/profil-narragora/skills/narragora-profils.md)). Il prend effet à la session suivante du profil.
