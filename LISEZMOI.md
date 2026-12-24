# Défi 2027 : mise en ligne (sur ordinateur, une seule fois)

1. **Chacun** se connecte sur statshunters.com avec Strava, crée un lien sur la page de partage et te l'envoie. Le lien ne doit pas expirer avant 2028 et doit donner accès aux activités.
2. Sur github.com, crée un dépôt **public** `defi-2027` et glisse dedans tout le contenu de ce dossier, y compris `.github` (dossier caché : Ctrl+H sous Linux, Cmd+Maj+. sur Mac).
3. *Settings > Pages > Source* : choisis **GitHub Actions**.
4. *Settings > Secrets and variables > Actions > New repository secret* : nom `LIENS`, valeur :

       Val=https://www.statshunters.com/share/xxxx
       Max=https://www.statshunters.com/share/xxxx
       Adrien=https://www.statshunters.com/share/xxxx
       Daniel=https://www.statshunters.com/share/xxxx

5. **Vérification** : *Actions > Mise à jour du défi > Run workflow*, tape `2026`, puis ouvre l'étape « Récupérer les km ». Tu dois retrouver vos totaux 2026 (Val : 211 km de course et 1220 km de vélo).
6. Relance avec la case vide. Le site est sur `https://TON-PSEUDO.github.io/defi-2027/`, puis se met à jour 3 fois par jour.

## Installer sur téléphone
Ouvre le site : sur Android (Chrome), menu ⋮ > *Ajouter à l'écran d'accueil* ; sur iPhone (Safari), *Partager > Sur l'écran d'accueil*.

## Modifier
Dans `site/config.json` : `objectif` pour le réajustement du 1er avril, `"bonus": true` quand quelqu'un réussit son test chrono.
Dans `update.py` : `COURSE` et `VELO` listent les activités comptées. Le home trainer compte, pas le vélo électrique.

## Bon à savoir
- Les liens restent secrets ; les prénoms et totaux de km sont publics.
- Les liens de données StatsHunters ne sont pas documentés officiellement : ils peuvent changer. En cas d'échec, les derniers totaux restent affichés.
