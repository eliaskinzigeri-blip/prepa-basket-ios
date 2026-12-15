# Prépa Basket pour iPhone

Coquille iPhone (Capacitor) de [Prépa Basket](https://prepa-basket.vercel.app) : l'appli charge le site en ligne,
toujours à jour, avec les modules natifs : Bluetooth (ceinture cardio, rameur, balance), Face ID, rappels de séance,
PrepaVision (sauts mesurés en 3D, suivi du ballon au dribble) et liens `prepabasket://<page>`. Sans connexion, une page propose de réessayer.

Le code de l'appli est dans le dépôt (privé) `prepa-basket` ; celui-ci ne contient que la coquille, compilée
gratuitement par GitHub Actions à chaque push sur `main`.

## Installer avec SideStore

- Ajouter la source : `https://raw.githubusercontent.com/eliaskinzigeri-blip/prepa-basket-ios/ios-build/source.json`
  (SideStore › Sources › +), puis installer Prépa Basket.
- Ou télécharger l'IPA depuis la version « latest » et l'ajouter dans SideStore (My Apps, +).

Les nouvelles versions de l'IPA ne sont nécessaires que si un module natif change : tout le reste arrive par le site.

La source historique (`prepa-basket-app`, branche `sidestore`) suit aussi ces IPA : une appli installée avec
elle se met à jour sans rien changer dans SideStore.
