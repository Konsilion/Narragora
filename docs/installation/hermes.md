# Installer Hermes Agent

Hermes Agent est le harness qui orchestre tout le dispositif : c'est lui qui pilote le crawl, la recherche web, la conversion des documents et le peuplement de l'ontologie.

## 1. Installer Hermes

Les instructions ci-dessous sont tirées de la [documentation officielle](https://hermes-agent.nousresearch.com/docs/getting-started/installation){: target="_blank"}. En cas de divergence, la documentation officielle fait foi.

=== "Linux"

    ```bash
    curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
    ```

    Puis rechargez votre shell et démarrez :

    ```bash
    source ~/.bashrc  # ou: source ~/.zshrc
    hermes
    ```

    !!! info "Linux : à savoir"

        - Le script a besoin de `git`, `curl`, `tar` et des utilitaires SHA-256.
        - Sur glibc Linux, le Node.js géré a besoin de `libatomic.so.1` ; l'installateur installe le paquet de votre distribution (`libatomic1` sur apt/zypper, `gcc-libs` sur pacman) — il peut demander votre mot de passe sudo une seule fois.
        - L'installation atterrit dans `~/.hermes/hermes-agent/`, le lanceur dans `~/.local/bin/hermes`, les données dans `~/.hermes/`.

=== "Windows"

    ```powershell
    iex (irm https://hermes-agent.nousresearch.com/install.ps1)
    ```

    Aucun droit administrateur requis. L'installation atterrit dans `%LOCALAPPDATA%\hermes\` et ajoute `hermes` au PATH utilisateur — **ouvrez un nouveau terminal** après l'installation, puis vérifiez :

    ```powershell
    Get-Command hermes
    ```

    !!! tip "Windows : natif ou WSL2 ?"

        - **Natif** convient pour l'usage courant du dispositif (chat, gateway, navigateur, outils).
        - **WSL2** est utile si vous voulez un environnement POSIX complet (le terminal embarqué du dashboard l'exige). Dans ce cas : `wsl --install`, puis la commande Linux ci-dessus à l'intérieur de WSL2.

=== "macOS"

    ```bash
    curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
    ```

    Puis rechargez votre shell et démarrez :

    ```bash
    source ~/.zshrc
    hermes
    ```

    !!! warning "macOS : Apple Silicon uniquement"

        L'installateur et l'application Desktop ne supportent que les Mac **Apple Silicon** (arm64). Les Mac Intel (x86_64) ne sont pas une plateforme supportée pour le Desktop (le CLI reste installable en ligne de commande).

!!! note "Application Desktop (macOS ou Windows)"

    Pour installer aussi l'application graphique **Hermes Desktop**, téléchargez le paquet correspondant à votre plateforme depuis le [site officiel](https://hermes-agent.nousresearch.com/){: target="_blank"} :

    - **Windows** : ouvrir le fichier `.appinstaller` avec Windows App Installer (MSIX signé ; nécessite Windows 11 22H2 ou plus récent).
    - **macOS** : ouvrir le DMG, puis copier `Hermes.app` dans Applications.

    Les paquets Desktop embarquent l'agent, Python et les dépendances — le premier lancement ne construit rien. Après une installation en ligne de commande seule, `hermes desktop` peut installer le Desktop ensuite.

!!! failure "Méthodes non supportées"

    Le site officiel liste comme **non supportées** les installations via `pip`/PyPI (`pip install hermes-agent`, `uv tool install`, etc.), via `brew`, ou via l'AUR. Utilisez uniquement les méthodes ci-dessus.

## 2. Configurer le modèle

Au premier lancement, Hermes propose la configuration (fournisseur, modèle). Le dispositif utilise le modèle **zai-glm-5-3** comme modèle principal :

```bash
hermes model      # choisir le fournisseur et le modèle
hermes setup      # ou l'assistant de configuration complet
```

## 3. Importer le profil du dispositif

Le dispositif fonctionne avec **un seul profil Hermes**, fourni par l'équipe. Ce profil unique accompagne l'agent sur **tous les volets du dispositif** : la conduite de l'enquête (stratégies, requêtes web, analyse de réseau) et la compréhension de l'ontologie (peuplement, entités et relations, cohérence).

Le profil s'importe dans le dossier des profils de votre installation (`~/.hermes/profiles/` sous Linux/macOS, `%LOCALAPPDATA%\hermes\profiles\` sous Windows). Après import, vérifiez qu'il apparaît dans la liste des profils disponibles.

## 4. Demander l'installation de Crawl4ai

Crawl4ai n'est pas installé d'emblée : c'est l'agent qui l'installe quand il en a besoin. Lors de la première vague d'enquête, l'agent demandera à exécuter :

```bash
pip install crawl4ai
```

Validez l'installation quand l'agent la propose — c'est le comportement attendu.

## 5. Brancher les API externes

Deux services externes demandent une clé API à configurer dans votre environnement :

- **Brave Search** — la clé API permet à l'agent de faire ses recherches web. Voir [services web](services.md#brave-search).
- **MinerU** — la clé API permet la conversion des PDF en Markdown. Voir [services web](services.md#mineru).

Une fois Hermes installé et le profil importé, connectez la [base Zotero commune](zotero.md).
