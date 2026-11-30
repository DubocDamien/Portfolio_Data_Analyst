# Guide pas à pas : Publier votre Portfolio sur GitHub (`Portfolio-Data-Analyst`)

Sur GitHub, un fichier nommé exactement **`README.md`** placé à la racine de votre dépôt s'affiche automatiquement comme une page web professionnelle dès que quelqu'un visite votre lien. Il est à la fois visuellement propre pour les recruteurs et 100 % lisible par les moteurs de recherche, ATS et IA.

## Étape 1 : Mettre votre portfolio en ligne (100 % sur le site web, en 3 minutes)

Vous n'avez **aucune ligne de commande** à taper pour commencer :

1. Connectez-vous sur [github.com](https://github.com) et ouvrez votre dépôt **`Portfolio-Data-Analyst`**.

2. Vérifiez si un fichier `README.md` existe déjà :

   * **Cas A — Le dépôt est vide :** cliquez sur le lien bleu **`creating a new file`** (au milieu de la page). Dans le champ de nom de fichier en haut (`Name your file...`), tapez exactement : `README.md`

   * **Cas B — Un fichier `README.md` existe déjà :** cliquez dessus, puis cliquez sur l'icône **crayon** (Edit this file) en haut à droite du cadre.

3. **Copiez tout le contenu** du fichier `README.md` que je viens de vous générer et **collez-le** dans la grande zone de texte sur GitHub.

4. **Personnalisez la ligne Contact** tout en haut du fichier (remplacez `[Votre email]`, le lien LinkedIn, votre téléphone et votre zone de mobilité).

5. Cliquez sur l'onglet **`Preview`** (en haut à gauche de la zone d'édition) pour vérifier que les badges, les tableaux et les titres s'affichent proprement.

6. Cliquez sur le bouton vert **`Commit changes...`** en haut à droite, laissez le message par défaut (ou écrivez *« Mise en ligne du portfolio Data Analyst »*), puis confirmez en cliquant sur **`Commit changes`**.

Votre page portfolio est immédiatement en ligne à l'adresse :

`https://github.com/VOTRE-PSEUDO/Portfolio-Data-Analyst`

## Étape 2 : Déposer vos fichiers de projets dans le dépôt (recommandé)

Pour qu'un recruteur ou votre évaluateur puisse aussi consulter vos notebooks, présentations ou applications directement depuis votre portfolio, vous pouvez organiser votre dépôt en sous-dossiers :

```
Portfolio-Data-Analyst/
├── README.md
├── 01_Bottleneck_DataQuality_ML/
│   └── (notebook .ipynb + documentation PDF)
├── 02_ONCFM_Faux_Billets/
│   └── (notebook .ipynb + app Streamlit .py + présentation PDF)
├── 03_DWFA_PowerBI/
│   └── (présentation PDF + captures d'écran du dashboard)
├── 04_La_Poule_qui_Chante/
│   └── (notebooks .ipynb + présentation PDF)
└── 05_SQL_Assurance_dbcontrats/
    └── (document technique PDF + liste des requêtes PDF)

```

### Comment créer un dossier et y déposer vos fichiers sans ligne de commande :

1. Sur la page principale de **`Portfolio-Data-Analyst`**, cliquez sur **`Add file`** (en haut à droite) → **`Upload files`**.

   * *Astuce :* Si vous glissez-déposez directement un dossier entier depuis votre explorateur Windows (par exemple `02_ONCFM_Faux_Billets`), GitHub recrée automatiquement le dossier et importe tous les fichiers dedans.

2. En bas de la page, cliquez sur le bouton vert **`Commit changes`**.

3. **Règle d'or sécurité / poids :**

   * Ne téléversez **jamais** votre dossier `venv_p13` (trop lourd et inutile sur GitHub).

   * Ne téléversez **aucune donnée confidentielle ou personnelle** (respect RGPD).

   * GitHub limite chaque fichier individuel à **25 Mo** via l'interface web (vos notebooks `.ipynb`, scripts `.py` et présentations exportées en `.pdf` passent sans problème ; pour Power BI, privilégiez des captures d'écran ou la présentation PDF afin que tout s'affiche directement dans le navigateur).

### Comment ajouter un lien cliquable dans votre `README.md` vers un dossier :

Une fois un dossier importé (par exemple `02_ONCFM_Faux_Billets`), éditez votre `README.md` et ajoutez simplement sous le titre du projet :

```
**Livrables :** [Accéder aux notebooks et à l'application Streamlit](./02_ONCFM_Faux_Billets)

```

## Étape 3 (Optionnelle) : Activer une version "Site Web" via GitHub Pages

Si vous souhaitez aussi disposer d'une adresse web dédiée sans l'interface technique de GitHub :

1. Dans votre dépôt, cliquez sur l'onglet **`Settings`** (en haut).

2. Dans le menu de gauche, cliquez sur **`Pages`**.

3. Dans la section **Build and deployment** → **Branch**, sélectionnez **`main`** (ou `master`) et laissez **`/ (root)`**, puis cliquez sur **`Save`**.

4. Après 1 à 2 minutes, GitHub affiche en haut de la page l'adresse publique de votre portfolio web :

   `https://VOTRE-PSEUDO.github.io/Portfolio-Data-Analyst/`

## Étape 4 : Vérifier que votre dépôt est bien visible et prêt pour OpenClassrooms

1. **Visibilité publique :** Dans `Settings` → `General` → tout en bas (`Danger Zone`), vérifiez que votre dépôt est bien en mode **Public** (sinon ni les recruteurs ni votre évaluateur ne pourront l'ouvrir).

2. **Description du dépôt :** Sur la page principale du dépôt, cliquez sur la roue crantée à côté de **`About`** (colonne de droite) pour ajouter :

   * Description : *« Portfolio Data Analyst — Projets Python, SQL, Power BI, Machine Learning & Data Quality »*

   * Topics (mots-clés) : `data-analyst`, `python`, `sql`, `power-bi`, `machine-learning`, `pandera`, `streamlit`

3. **Dépôt du Livrable 3 sur la plateforme OpenClassrooms :**

   Dans votre dossier ZIP final OpenClassrooms, placez votre fichier **`Duboc_Damien_3_portfolio_112026.pdf`** (généré précédemment) **en y ajoutant le lien cliquable vers votre dépôt GitHub** en haut de la première page. Vous sécurisez ainsi l'évaluation : l'évaluateur dispose à la fois du lien GitHub en ligne et d'une version PDF consultable même hors connexion.
