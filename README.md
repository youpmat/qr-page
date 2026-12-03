# Page QR — https://youpmat.github.io/qr-page/

## Fichiers

- `index.html` — la page affichée quand on scanne le QR code.
- `assets/portrait.png` — portrait avec fond transparent (intégré dans la page).
- `assets/portrait-gold.png` — version sur fond doré.
- `assets/portrait-original.jpg` — photo d'origine.
- `qrcode.png` / `qrcode.svg` — le QR code à partager ou imprimer.
- `generer_qr.py` — script pour régénérer le QR si l'URL change.
- `remove_bg.py` — script de découpe du portrait (OpenCV, gratuit).

## Mise en ligne (interface web GitHub, sans partager de mot de passe)

1. Va sur https://github.com/new
2. **Repository name** : `qr-page`
3. Laisse **Public** coché. Ne coche **rien d'autre** (pas de README, pas de `.gitignore`, pas de licence).
4. Clique **Create repository**.
5. Sur la page du dépôt, clique **Add file** → **Upload files**.
6. Glisse `index.html` (et `qrcode.png` / `qrcode.svg` si tu veux les garder accessibles en ligne).
7. Clique **Commit changes**.
8. Dans le menu de gauche du dépôt : **Settings** → **Pages**.
9. Sous **Build and deployment** :
   - **Source** : `Deploy from a branch`
   - **Branch** : `main` / `/(root)`
   - Clique **Save**.
10. Attends 1 à 3 minutes, puis ouvre https://youpmat.github.io/qr-page/ pour vérifier.

## Modifier la page plus tard

Remplace `index.html` via **Upload files** → **Commit changes**.
Le QR code reste valide : l'URL ne change pas, seul le contenu de la page évolue.

## Vérifier le QR

Scanne `qrcode.png` avec l'appareil photo du téléphone. Il doit ouvrir
`https://youpmat.github.io/qr-page/`.
