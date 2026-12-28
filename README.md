# FluXlock pour Homebrew

**macOS, version 2.8.3.** Les paquets publics utilisent une signature ad hoc. Homebrew peut les copier, mais Gatekeeper peut bloquer leur exécution. Une version signée avec Developer ID et notarisée est requise pour le parcours d’installation standard. [Sécurité de macOS](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web)

Choisis le paquet qui correspond à ton usage.

```sh
# Interface graphique sur macOS
brew install --cask tiemtore-dev/fluxlock/fluxlock

# CLI autonome sur macOS ou Linux x64
brew install --cask tiemtore-dev/fluxlock/fluxlock-cli
fluxlock --version
fl --version
```

Les deux paquets peuvent cohabiter. Le cask graphique installe `FluXlock.app`. Le cask CLI installe les commandes `fluxlock` et `fl`. Si tu utilisais déjà le CLI autonome, `type -a fluxlock fl` montre quelle installation le terminal utilise.

| Système | Interface via Brew | CLI via Brew |
| --- | --- | --- |
| macOS Apple Silicon | DMG ARM64 | ZIP ARM64 |
| macOS Intel | DMG x64 | ZIP x64 |
| Linux x64 | [AppImage à télécharger](https://github.com/Tiemtore-dev/fluxlock-releases/releases/latest) | ZIP Linux x64 glibc |
| Windows x64 | [Installateur à télécharger](https://github.com/Tiemtore-dev/fluxlock-releases/releases/latest) | [ZIP à télécharger](https://github.com/Tiemtore-dev/fluxlock-releases/releases/latest) |

Homebrew choisit le paquet et vérifie son SHA-256 avant de l’installer. Les ZIP CLI Homebrew ne demandent ni Python ni compilation sur la machine de l’utilisateur. Linux ARM64 n’a pas de paquet FluXlock publié.

Sous Linux, le CLI actuel utilise les bibliothèques système GTK 3 et WebKitGTK 4.1. Sur Ubuntu x64, installe-les au besoin avec `sudo apt install libwebkit2gtk-4.1-0`. [Paquet Ubuntu et dépendances](https://packages.ubuntu.com/noble/libwebkit2gtk-4.1-0)

## Mettre à jour

```sh
brew update
brew outdated --cask --greedy
brew upgrade --cask tiemtore-dev/fluxlock/fluxlock-cli
brew upgrade --cask --greedy tiemtore-dev/fluxlock/fluxlock
```

Le CLI installé ici est géré par Homebrew. Utilise `brew upgrade` pour le mettre à jour. L’interface graphique conserve aussi sa vérification intégrée. Pour désinstaller l’un des paquets, utilise `brew uninstall --cask` suivi de son nom. Le tap ne contient aucune règle de suppression des coffres.

## Publier une version dans le tap

Après la publication d’une release stable dans [fluxlock-releases](https://github.com/Tiemtore-dev/fluxlock-releases/releases), lance `python3 scripts/update-casks.py` depuis ce dépôt. Le script lit les empreintes publiées par l’API GitHub et exige les cinq paquets prévus. Vérifie le diff, teste le téléchargement des casks, puis publie les deux définitions ensemble. Chaque URL est liée à un tag précis.

Le choix de deux casks suit la distribution de paquets binaires de Homebrew et l’exemple de 1Password. La syntaxe a été vérifiée avec la documentation du DSL et Homebrew 7.0.22. [Documentation des taps](https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap) · [DSL des casks](https://docs.brew.sh/Cask-Cookbook) · [1Password](https://formulae.brew.sh/cask/1password) · [1Password CLI](https://formulae.brew.sh/cask/1password-cli) · [API des releases](https://docs.github.com/en/rest/releases/releases#get-the-latest-release)
