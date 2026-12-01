# Damien Duboc — Portfolio Data Analyst

**Data Analyst & Consultant Data** · Python · SQL (MySQL & Snowflake) · dbt · Power BI · Machine Learning · Data Quality · RGPD

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-MySQL%20%7C%20Snowflake-4479A1?style=flat&logo=mysql&logoColor=white)
![dbt](https://img.shields.io/badge/Data%20Engineering-dbt-FF694B?style=flat&logo=dbt&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%7C%20Power%20Query-F2C811?style=flat&logo=powerbi&logoColor=black)
![Scikit-Learn](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![Pandera](https://img.shields.io/badge/Data%20Quality-Pandera-0D6E7A?style=flat)
![Streamlit](https://img.shields.io/badge/Déploiement-Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)

> **Positionnement professionnel :** Data Analyst orienté valeur métier, capable de couvrir l'ensemble de la chaîne de valeur de la donnée — de la modélisation SQL conforme RGPD et l'architecture moderne Snowflake/dbt jusqu'à l'audit qualité automatisé (`Pandera`), au pilotage décisionnel Power BI et au déploiement d'applications de Machine Learning (`Scikit-learn`, `Streamlit`). Formé à une posture de consultant, je conçois des livrables reproductibles, documentés et directement actionnables par les équipes métier.

**Contact :** duboc.damien@gmail.com · [LinkedIn](https://www.linkedin.com/in/damien-duboc-4199b31bb/)

## Sommaire

1. [Synthèse des compétences et stack technique](#1-synthèse-des-compétences-et-stack-technique)
2. [Cartographie chronologique des 12 réalisations](#2-cartographie-chronologique-des-12-réalisations)
3. [Études de cas détaillées (Preuves de compétences)](#3-études-de-cas-détaillées-preuves-de-compétences)
4. [Système de veille métier et technologique](#4-système-de-veille-métier-et-technologique)
5. [Bilan de montée en compétences sur le référentiel Data Analyst](#5-bilan-de-montée-en-compétences-sur-le-référentiel-data-analyst)

## 1. Synthèse des compétences et stack technique

| Domaine d'expertise | Outils, langages et librairies | Compétences opérationnelles démontrées |
| :--- | :--- | :--- |
| **Data Engineering & Cloud** | Snowflake, dbt, SQL avancé (`CTE`, `UNPIVOT`, Window Functions), Git, Bash, `venv`, `requirements.txt` | Architecture analytique en 4 couches (*Sources, Staging, Intermediate, Mart*), seeds, tests de données automatisés (`not_null`, `unique`), environnements reproductibles. |
| **Bases de données & RGPD** | MySQL, MySQL Workbench, SQL (DDL & DQL), Modélisation 3FN, RGPD | Dictionnaire de données, schémas relationnels normalisés (1-N et 3FN), contraintes `PK`/`FK`/`ENUM`, anonymisation (suppression de données nominatives) et audit de confidentialité. |
| **Programmation & Data Quality** | Python, Pandas, NumPy, Pandera, YData Profiling, Jupyter Notebook, OpenPyXL | Pipelines multi-sources, contrats de données pré et post-fusion, détection d'anomalies métier croisées et de lignes orphelines, exports automatisés vers Excel. |
| **Machine Learning & Statistiques** | Scikit-learn, SciPy, Statsmodels, Joblib, Streamlit | Classification supervisée (Régression Logistique, Random Forest, KNN), clustering (K-Means, CAH Ward, DBSCAN), ACP, cercle des corrélations, séries temporelles, tests statistiques (Spearman, Kruskal-Wallis, Gini, Pareto), déploiement web. |
| **Business Intelligence & DataViz** | Power BI Desktop, Power Query, DAX, Plotly, Matplotlib, Seaborn, Excel (TCD), PowerPoint | Modélisation en étoile, Blueprint fonctionnel, tableaux de bord interactifs multi-échelles, scoring composite, visuels personnalisés (Gantt), restitutions COMEX. |
| **Pilotage & Posture Consultant** | Cahier des charges fonctionnel, Backlog, Kanban, Registre des risques, Veille IA | Cadrage métier, veille technologique comparative documentée, arbitrages objectifs multi-critères, documentation technique et acculturation des équipes métier. |

## 2. Cartographie chronologique des 12 réalisations

Les douze projets ci-dessous sont présentés dans leur **ordre chronologique de réalisation** (du Projet 2 au Projet 13), illustrant la progression complète des fondamentaux en reporting et SQL jusqu'à l'ingénierie Cloud (Snowflake/dbt), la Business Intelligence, le Machine Learning industrialisé et le pilotage de projet augmenté par l'IA.

| # | Projet | Compétences dominantes | Outils clés | Résultat marquant |
| :--- | :--- | :--- | :--- | :--- |
| **P2** | [**Faites une analyse de ventes pour un e-commerce**](#projet-2) *(Le Grand Marché)* | Reporting marketing, DataViz, Suivi affiliés | Excel (TCD), DataViz, PowerPoint | Diagnostic 12 mois ; 3 leviers de croissance Q2 |
| **P3** | [**Requetez une base de données avec SQL**](#projet-3) *(Base `dbcontrats`)* | Conception BDD relationnelle, SQL DDL/DQL | MySQL, MySQL Workbench, SQL | 69 251 lignes chargées ; 12 requêtes métier |
| **P4** | [**Réalisez une étude de santé publique avec R ou Python**](#projet-4) *(Étude FAO)* | Analyse exploratoire Python, Storytelling | Python, Pandas, Matplotlib, Seaborn | Quantification pertes & sécurité alimentaire |
| **P5** | [**Créez et utilisez une base de données immobilière avec SQL**](#projet-5) *(Laplace Immo)* | Modélisation 3FN, SQL avancé, Conformité RGPD | MySQL, CTE, Window Functions, RGPD | 5 tables 3FN ; 34 151 ventes ; 100 % anonymisé |
| **P6** | [**Optimisez la gestion des données d'une boutique avec R ou Python**](#projet-6) *(Bottleneck)* | Nettoyage multi-sources, Outliers, KPIs métier | Python, Pandas, NumPy, Plotly, Seaborn | 12 types d'anomalies traitées ; 143 680 € de CA |
| **P7** | [**Créez un tableau de bord dynamique avec Power BI pour visualiser l'avancement de projets**](#projet-7) | Modélisation BI, Visuel Gantt, Ergonomie UX | Power BI Desktop, Gantt, Modèle relationnel | Pilotage chronologique interactif clé en main |
| **P8** | [**Analysez l'évolution de profils sociodémographiques avec DBT**](#projet-8) *(OpenClassrooms vs INSEE)* | Data Warehouse, dbt 4 couches, Tests & RGPD | Snowflake, dbt, SQL (`UNPIVOT`), Git | 4 647 profils modélisés ; +27,8 pts en IDF |
| **P9** | [**Analysez les ventes d'une librairie avec R ou Python**](#projet-9) *(Librairie Lapage)* | Séries temporelles, Tests statistiques, Pareto | Python, SciPy, Statsmodels, Plotly | 679 532 ventes analysées ; 4 comptes B2B isolés |
| **P10** | [**Faites une étude sur l'eau potable**](#projet-10) *(Drink Water For All)* | BI multi-échelles, Modélisation, Scoring | Power BI, Power Query, DAX, Blueprint | Dashboard 4 vues ; priorisation pays cibles |
| **P11** | [**Produisez une étude de marché avec Python**](#projet-11) *(La Poule qui Chante)* | Analyse PESTEL, ACP, Clustering CAH/K-Means | Python, Scikit-learn, SciPy, Plotly | 156 pays segmentés ; shortlist 7 marchés |
| **P12** | [**Détectez des faux billets avec Python**](#projet-12) *(ONCFM)* | ML supervisé, Imputation, Déploiement web | Scikit-learn, Joblib, Streamlit | 99,0 % précision ; ROC AUC 0,9995 ; app web |
| **P13** | [**Pilotez un projet data augmenté avec l'IA et créez votre portfolio de professionnel**](#projet-13) *(Bottleneck IA)* | Data Quality, Clustering ML, Pilotage & IA critique | Python, Pandera, Scikit-learn, ACP, Plotly | 100 % anomalies bloquées ; 3 segments actionnables |

## 3. Études de cas détaillées (Preuves de compétences)

<a id="projet-2"></a>
### Projet 2 — Faites une analyse de ventes pour un e-commerce (Le Grand Marché)

**Dossier du dépôt :** `Projet_2_Faites_une_analyse_de_ventes _pour_un_e-commerce`  
**Catégorie :** Reporting marketing et Data Visualisation  
**Outils :** Excel (TCD, suivi `clients_affilies.xlsx`), DataViz (double axe, barres empilées, boxplots, scatter), PowerPoint

* **Contexte et besoin métier :** Produire le rapport mensuel des performances marketing d'un site e-commerce multi-secteurs (*nourriture*, *biens de consommation*, *high-tech*) afin d'expliquer l'évolution du chiffre d'affaires et de définir les actions prioritaires du trimestre suivant.
* **Données (sources, qualité, limites) :** Historique mensuel sur 12 mois (mars 2019 – février 2020) combinant chiffre d'affaires, volumes de ventes, visites web, durée des sessions d'achat, montant du panier et fichier Excel des clients affiliés.
* **Démarche (choix, outils, étapes) :** Exploitation de tableaux croisés dynamiques Excel et sélection de 5 formats graphiques adaptés à chaque question (double axe CA/ventes, barres empilées sectorielles, courbes ventes/visites, boîtes à moustaches de dispersion du temps de session, nuage de points temps passé / panier).
* **Résultats, impact et recommandations :** Mise en évidence de la transition commerciale — la baisse provoquée par l'arrêt du secteur *high-tech* est progressivement compensée par l'essor rapide du secteur *nourriture* — et confirmation de la relation positive entre temps passé sur le site et montant du panier. Formulation de 3 axes d'action Q2 : augmenter le taux de conversion, mettre en avant des produits d'appel et encourager le temps de visite.
* **Limites et prochaines pistes :** Vision globale sans attribution par levier d'acquisition. Prochaines pistes : suivre la conversion par canal marketing et par cohorte d'affiliés.

---

<a id="projet-3"></a>
### Projet 3 — Requetez une base de données avec SQL (Base `dbcontrats`)

**Dossier du dépôt :** `Projet_3_Requetez_une_base_de_données_avec_SQL`  
**Catégorie :** Bases de données relationnelles et SQL  
**Outils :** MySQL, MySQL Workbench, SQL (DDL & DQL), Modélisation 1-N

* **Contexte et besoin métier :** Concevoir une base de données relationnelle normalisée pour centraliser des contrats d'assurance habitation et leur référentiel géographique, puis répondre par requêtes SQL aux questions d'exploitation métier.
* **Données (sources, qualité, limites) :** Deux fichiers CSV structurés : `CONTRAT.CSV` (**30 335 contrats**) et `REGION.CSV` (**38 916 communes**), reliés par la clé géographique unique `Code_dep_code_commune`.
* **Démarche (choix, outils, étapes) :** Rédaction d'un dictionnaire de données et d'un schéma relationnel normalisé de cardinalité 1-N. Typage adapté aux contraintes du réel : `ENUM` pour encadrer les modalités métier, `VARCHAR` pour gérer les codes départementaux corses (`2A`, `2B`) et les tranches de capitaux assurés, moteur `InnoDB` et encodage `utf8mb4_unicode_ci`. Création des tables (`PRIMARY KEY`, `FOREIGN KEY`), chargement intégral des 69 251 lignes sous MySQL Workbench, rédaction de **12 requêtes SQL métier** (`INNER JOIN`, `GROUP BY`, `HAVING`, `AVG`, `ROUND`, `ORDER BY`, `LIMIT`, `CASE WHEN` unifiant les arrondissements parisiens) et livraison d'une documentation technique complète.
* **Résultats, impact et recommandations :** Base auditable délivrant des indicateurs d'exploitation immédiats : 25 620 contrats en résidence principale, cotisation moyenne de 19,33 €/mois (36,40 € à Paris, 1er département), surface moyenne de 52 m² à Paris, 589 formules Intégral en Pays de la Loire, 4 821 contrats consolidés sur Paris et 14 177 en Île-de-France.
* **Limites et prochaines pistes :** Le stockage en tranches texte empêche le calcul exact de la valeur moyenne des biens assurés, et les `ENUM` imposent une altération de schéma en cas de nouvelle catégorie. Prochaines pistes : externaliser les référentiels en tables dédiées et indexer les colonnes de filtrage récurrentes.

---

<a id="projet-4"></a>
### Projet 4 — Réalisez une étude de santé publique avec R ou Python (Étude FAO)

**Dossier du dépôt :** `Projet_4_Réalisez_une_étude_de_santé_publique_avec_R_ou_Python`  
**Catégorie :** Analyse exploratoire Python et Storytelling  
**Outils :** Python, Jupyter Notebook, Pandas, Matplotlib, Seaborn, PowerPoint

* **Contexte et besoin métier :** Dresser un état des lieux chiffré de la sécurité alimentaire mondiale (2013–2017, focus 2017) afin d'objectiver les causes structurelles de la sous-nutrition, les flux d'aide alimentaire et les leviers d'optimisation des ressources.
* **Données (sources, qualité, limites) :** Quatre jeux de données FAO : `population.csv` (1 416 lignes), `dispo_alimentaire.csv` (15 605 lignes), `aide_alimentaire.csv` (1 475 lignes) et `sous_nutrition.csv` (1 218 lignes). Harmonisation des unités (milliers, tonnes, millions), traitement des valeurs manquantes, des seuils `<0.1` et des périodes triennales.
* **Démarche (choix, outils, étapes) :** Nettoyage et fusion multi-tables sous Pandas, écriture d'une fonction dédiée (`extraire_annee_milieu`) pour aligner les périodes triennales sur les années civiles, bilans caloriques par pays et par filière, graphiques Matplotlib/Seaborn et restitution en 16 slides autour du fil conducteur *« Paradoxe alimentaire mondial : assez pour tous, mais mal distribué »*.
* **Résultats, impact et recommandations :** En 2017, **7,1 % de la population mondiale** (~536 M d'individus) souffre de sous-nutrition alors que la disponibilité mondiale (20 918 milliards de kcal/jour) pourrait nourrir **118 % de la population** à 2 358 kcal/jour (et **97 %** avec les seuls végétaux). Trois constats clés : 36,1 % des céréales alimentent le bétail (42,9 % l'alimentation humaine), les pertes alimentaires (~452 283 tonnes) équivalent aux besoins annuels de **353,4 M de personnes** (~2/3 des personnes sous-alimentées), et la Thaïlande exporte **83,4 % de son manioc** (potentiel de 46 M de personnes nourries).
* **Limites et prochaines pistes :** Moyennes nationales masquant les disparités locales et absence de données logistiques. Prochaines pistes : croiser ces bilans avec les niveaux de revenus locaux et les infrastructures de conservation.

---

<a id="projet-5"></a>
### Projet 5 — Créez et utilisez une base de données immobilière avec SQL (Laplace Immo)

**Dossier du dépôt :** `Projet_5_Créez_et_utilisez_une_base_de_données_immobilière_avec_SQL`  
**Catégorie :** Bases de données relationnelles (3FN), SQL avancé et Gouvernance RGPD  
**Outils :** MySQL (`projet_5`), SQL avancé (CTE, fonctions de fenêtrage `SUM`/`RANK OVER`, tables temporaires), Modélisation 3FN, RGPD

* **Contexte et besoin métier :** Concevoir une base de données immobilière normalisée et conforme au RGPD à partir des données de Demandes de Valeurs Foncières (DVF), puis produire des analyses de marché avancées en SQL pour guider les orientations commerciales d'un réseau d'agences immobilières.
* **Données (sources, qualité, limites) :** **34 151 transactions immobilières** DVF (1er semestre 2020) contenant initialement des identifiants nominatifs (noms et prénoms d'acheteurs) présentant un risque de non-conformité réglementaire.
* **Démarche (choix, outils, étapes) :** Audit de sensibilité et anonymisation complète conforme **RGPD** (suppression systématique des noms et prénoms des acheteurs et vérification d'absence totale de donnée sensible résiduelle). Conception et implémentation d'un schéma relationnel en **3e Forme Normale (3FN)** composé de **5 tables** sous MySQL (`projet_5`). Rédaction de requêtes analytiques avancées mobilisant des **CTE** (`WITH`), des **fonctions de fenêtrage** (`SUM() OVER`, `RANK() OVER`) et des **tables temporaires**.
* **Résultats, impact et recommandations :** Base immobilière fiable, normalisée et 100 % conforme RGPD délivrant des indicateurs clés de marché : **44 % des ventes** se concentrent en Île-de-France et le volume d'activité affiche une hausse de **+3,7 % entre le T1 et le T2 2020**, accompagnée de classements régionaux et départementaux par prix au mètre carré.
* **Limites et prochaines pistes :** Périmètre temporel limité au premier semestre 2020 (période atypique). Prochaines pistes : élargir l'ingestion sur plusieurs millésimes DVF et automatiser le contrôle PII (données personnelles) dès le script d'import.

---

<a id="projet-6"></a>
### Projet 6 — Optimisez la gestion des données d'une boutique avec R ou Python (Bottleneck)

**Dossier du dépôt :** `Projet_6_Optimisez_la_gestion_des_données_d'une_boutique_avec_R_ou_Python`  
**Catégorie :** Nettoyage de données, Statistiques descriptives et Analyse e-commerce  
**Outils :** Python, Pandas, NumPy, Plotly, Seaborn, Matplotlib, OpenPyXL

* **Contexte et besoin métier :** Réconcilier les exports ERP et Web d'un marchand de vins en ligne afin de calculer avec exactitude le chiffre d'affaires web, auditer la valorisation des stocks et des marges, et détecter les valeurs tarifaires atypiques.
* **Données (sources, qualité, limites) :** Trois exports Excel non alignés (`erp.xlsx`, `web.xlsx`, `liaison.xlsx`) présentant 12 catégories d'anomalies distinctes (prix négatifs, stocks négatifs, incohérences de statut de stock, marges négatives, SKU manquants ou non numériques, doublons `attachment` et références absentes du site web).
* **Démarche (choix, outils, étapes) :** Développement de fonctions Python modulaires d'exploration et de restitution (`Top_ou_flop`, `Pareto`, `Courbe_de_Lorenz`, `Heatmap_Spearman`, `Stats_groupées`), nettoyage méthodique de chacune des 12 anomalies, rapprochement des trois tables, détection comparative des outliers de prix (**Z-score** face à **IQR**), calcul des indicateurs de rentabilité et export consolidé vers Excel.
* **Résultats, impact et recommandations :** Établissement d'un bilan commercial fiabilisé : **143 680 € de chiffre d'affaires web**, **300 k€ de stock valorisé**, **marge moyenne de 61,3 %**, identification comparative des produits haut de gamme/outliers (**17 articles** au Z-score contre **36** par la méthode IQR) et mise en évidence par corrélation de Spearman de la relation prix/volumes ainsi que des poches de surstock. Ce socle analytique a ensuite servi de base à l'industrialisation IA du **Projet 13**.
* **Limites et prochaines pistes :** Phase initiale reposant sur des contrôles exploratoires manuels dans le notebook ; cette limite a été entièrement levée dans le **Projet 13** grâce aux contrats Pandera et au clustering K-Means.

---

<a id="projet-7"></a>
### Projet 7 — Créez un tableau de bord dynamique avec Power BI pour visualiser l'avancement de projets

**Dossier du dépôt :** `Projet_7_Créez un tableau de bord dynamique avec Power BI pour visualiser l'avancement de projets`  
**Catégorie :** Business Intelligence et Ergonomie utilisateur  
**Outils :** Power BI Desktop, Modélisation relationnelle (`DataModel`), Visuel personnalisé (Gantt)

* **Contexte et besoin métier :** Mettre à disposition des utilisateurs métier un tableau de bord Power BI facilitant le pilotage visuel et le suivi calendaire de l'avancement de projets.
* **Données (sources, qualité, limites) :** Données de suivi projet structurées et intégrées dans un modèle de données Power BI (`DataModel`) articulé par relations explicites (`DiagramLayout`).
* **Démarche (choix, outils, étapes) :** Construction du modèle relationnel dans Power BI Desktop, intégration d'un visuel personnalisé de type **diagramme de Gantt** pour la lecture temporelle et ajout de commandes UX (bouton de réinitialisation rapide des filtres).
* **Résultats, impact et recommandations :** Outil interactif prêt à l'emploi offrant une lecture chronologique immédiate de l'avancement et une navigation simplifiée pour des équipes non techniques.
* **Limites et prochaines pistes :** Actualisation locale en version Desktop ; passage envisageable sur Power BI Service avec rafraîchissement planifié et sécurité au niveau des lignes (RLS).

---

<a id="projet-8"></a>
### Projet 8 — Analysez l'évolution de profils sociodémographiques avec DBT (OpenClassrooms vs INSEE)

**Dossier du dépôt :** `Projet_8_Analysez_l'évolution_de_profils_sociodémographiques_avec_DBT`  
**Catégorie :** Data Engineering Cloud, Modélisation analytique et Conformité RGPD  
**Outils :** Snowflake, dbt (Data Build Tool), SQL avancé (`UNPIVOT`), Git, RGPD

* **Contexte et besoin métier :** Construire une chaîne de transformation analytique industrielle dans le cloud afin de comparer le profil sociodémographique des étudiants OpenClassrooms aux statistiques nationales INSEE, et identifier les zones géographiques et tranches d'âge sur- ou sous-représentées.
* **Données (sources, qualité, limites) :** Base interne de **4 647 étudiants** sur la période 2022–2025 croisée avec les recensements démographiques de l'INSEE (structurés en format large nécessitant un dépivotage et une table de correspondance régionale `insee_mapping.csv`). Contrainte stricte de confidentialité et de conformité RGPD sur les données étudiants.
* **Démarche (choix, outils, étapes) :** Mise en place d'un entrepôt **Snowflake** piloté par **dbt** selon une architecture modulaire en **4 couches** (*Sources, Staging, Intermediate, Mart*). Chargement du référentiel via un `seed` (`insee_mapping.csv`), restructuration des données INSEE par `UNPIVOT` SQL, déploiement de tests qualité automatisés dbt (`not_null`, `unique`) garantissant l'intégrité des modèles, et respect strict des règles RGPD.
* **Résultats, impact et recommandations :** Production de tables analytiques fiables et réactualisables démontrant deux écarts structurants par rapport à la population française : **45,2 % des étudiants résident en Île-de-France** (**+27,8 points** par rapport à la répartition INSEE) et les **20–24 ans** affichent une surreprésentation de **+7,3 points**. Recommandations orientées développement : renforcer l'acquisition marketing en régions hors IDF et adapter les campagnes de communication aux tranches d'âge sous-représentées.
* **Limites et prochaines pistes :** Comparaison focalisée sur l'âge et la région sans intégration du niveau de diplôme initial ni du statut professionnel. Prochaines pistes : enrichir le Mart dbt avec les taux de complétion par région et automatiser l'orchestration planifiée des runs dbt.

---

<a id="projet-9"></a>
### Projet 9 — Analysez les ventes d'une librairie avec R ou Python (Librairie Lapage)

**Dossier du dépôt :** `Projet_9_Analysez_les_ventes_d'une_librairie_avec_R_ou_Python`  
**Catégorie :** Analyse statistique avancée, Séries temporelles et Comportement client  
**Outils :** Python, Pandas, SciPy, Statsmodels, Plotly, Matplotlib

* **Contexte et besoin métier :** Réaliser un bilan commercial approfondi sur deux ans d'activité pour une librairie en ligne afin d'analyser les dynamiques temporelles du chiffre d'affaires, la concentration des clients et l'influence du profil démographique (âge, genre) sur les comportements d'achat.
* **Données (sources, qualité, limites) :** Historique transactionnel volumineux regroupant **679 532 transactions** sur deux années complètes (ventes, catalogue produits, base clients), nécessitant le traitement d'anomalies ponctuelles et la détection de clients professionnels aux volumes hors normes.
* **Démarche (choix, outils, étapes) :** Nettoyage et agrégation temporelle des ventes (tendance et saisonnalité via `Statsmodels`), mesure de la concentration commerciale par courbe de Lorenz (indice de Gini) et analyse de Pareto, puis validation rigoureuse des hypothèses comportementales par tests statistiques non paramétriques sous `SciPy` (corrélation de Spearman, test de Kruskal-Wallis et taille d'effet $\eta^2$).
* **Résultats, impact et recommandations :** Le chiffre d'affaires mensuel moyen atteint **501 528 €**. L'analyse met en évidence une forte concentration commerciale — **21,2 % des clients génèrent 80 % du CA** (Pareto) — et isole **4 grands comptes B2B** pesant à eux seuls **7,4 % du CA total** (faisant passer l'indice de Gini de $0{,}449$ à $0{,}405$ hors B2B). Les tests statistiques confirment une corrélation négative significative entre l'âge et le montant moyen du panier (Spearman $\rho = -0{,}6955$) ainsi qu'un effet net des catégories produits selon les profils (Kruskal-Wallis, $\eta^2 = 0{,}1141$). Recommandations : déployer une gestion de compte dédiée pour les 4 clients B2B et personnaliser les offres marketing par tranche d'âge.
* **Limites et prochaines pistes :** Historique de deux ans limité pour modéliser des cycles pluri-annuels et absence de données de marge unitaire par livre. Prochaines pistes : construire un modèle de prévision des ventes par catégorie (SARIMA/Prophet) et une segmentation RFM de la clientèle B2C.

---

<a id="projet-10"></a>
### Projet 10 — Faites une étude sur l'eau potable (ONG Drink Water For All)

**Dossier du dépôt :** `Projet_10_Faites_une_étude_sur_l'eau_potable`  
**Catégorie :** Business Intelligence, Modélisation relationnelle et Séries temporelles  
**Outils :** Power BI Desktop, Power Query, DAX, Blueprint fonctionnel, Bing Maps, PowerPoint

* **Contexte et besoin métier :** Doter l'ONG *Drink Water For All* (création d'infrastructures, modernisation de services existants, conseil aux administrations) d'un outil de pilotage interactif à trois échelles (mondiale, continentale, nationale) afin d'allouer l'aide internationale vers les pays à plus fort impact humain.
* **Données (sources, qualité, limites) :** Croisement de 5 tables publiques OMS et FAO couvrant 2000–2018 (mortalité sur 2016) et jusqu'à 239 pays : `Population` (20 914 lignes), `BasicAndSafelyManagedDrinkingWaterServices` (10 476 lignes), `MortalityRateAttributedToWater` (549 lignes), `PoliticalStability` (3 526 lignes) et `RegionCountry` (194 lignes).
* **Démarche (choix, outils, étapes) :** Cadrage amont par un **Blueprint fonctionnel** reliant chaque besoin métier à sa mesure, sa visualisation et ses filtres. Nettoyage traçable sous Power Query (promotion d'en-têtes, pivotage des granularités rural/urbain/genre, typage, clés composites Année/Pays), modélisation relationnelle articulée autour de `Population` et des dimensions `Dim_Year` et `RegionCountry`, écriture des mesures DAX et réalisation d'un dashboard Power BI à 4 vues avec 4 filtres dynamiques (Année, Région, Pays, curseur Stabilité politique), cartes géographiques et mise en forme conditionnelle.
* **Résultats, impact et recommandations :** État des lieux sur 7,62 milliards d'habitants (2018) : 870 363 décès liés à l'eau en 2016 (12,56 pour 100 000 habitants), concentrés à 54 % en Afrique (62 % d'accès basique contre 97 % en Europe) et à 90 % sur l'ensemble Afrique et Asie du Sud-Est. Construction d'un **score composite de priorisation** croisant indice de besoin (mortalité et déficit d'accès), indice de faisabilité (stabilité politique et urbanisation) et population. Recommandations différenciées : **création d'infrastructures** au Bénin, en Zambie et aux Comores ; **modernisation des services** en Asie du Sud-Est (Népal, Bhoutan, Bangladesh).
* **Limites et prochaines pistes :** Historique arrêté en 2018 et indicateur de mortalité disponible uniquement pour 2016. Prochaines pistes : connecter le modèle aux mises à jour annuelles OMS/FAO et intégrer le coût moyen d'intervention par bénéficiaire.

---

<a id="projet-11"></a>
### Projet 11 — Produisez une étude de marché avec Python (La Poule qui Chante)

**Dossier du dépôt :** `Projet_11_Produisez_une_étude_de_marché_avec_Python`  
**Catégorie :** Analyse multivariée, ACP et Clustering  
**Outils :** Python, Pandas, Scikit-learn (ACP, K-Means, StandardScaler), SciPy (CAH Ward), Plotly, Matplotlib, PowerPoint

* **Contexte et besoin métier :** Accompagner une entreprise agroalimentaire française de volailles dans la sélection objective de ses marchés export prioritaires afin d'éviter une prospection internationale coûteuse pays par pays.
* **Données (sources, qualité, limites) :** Consolidation de 6 sources (FAO disponibilité alimentaire 2017, population 2000–2018, PIB/habitant 2013–2017 ; CEPII distance capitale-capitale depuis Paris ; Banque Mondiale WGI stabilité politique ; table de correspondance pays) structurées selon une approche PESTEL. Après filtrage volaille, vérification comptable des pertes et retrait de la France et de 6 pays atypiques, la base finale couvre **156 pays** sur **10 variables quantitatives** sans valeur manquante.
* **Démarche (choix, outils, étapes) :** Standardisation (`StandardScaler`), réduction de dimension par **ACP** ($53{,}5\%$ de variance expliquée sur F1–F2 : $32{,}9\%$ sur F1 et $20{,}6\%$ sur F2), **CAH (méthode de Ward)** pour calibrer le nombre de groupes ($k = 5$), puis **K-Means** sur les 10 variables standardisées afin de préserver 100 % de l'information avant projection factorielle et restitution COMEX.
* **Résultats, impact et recommandations :** Identification de 5 clusters homogènes dont un **Cluster 2 prioritaire de 7 pays** riches, stables et fortement importateurs. Le classement par score d'attractivité place en tête le **Japon** (#1, forte dépendance aux importations, risque faible), l'**Allemagne** (#2, proximité logistique, solvabilité élevée, risque très faible) et le **Royaume-Uni** (#3, volumes massifs). Recommandation d'un déploiement séquentiel : proximité UE à court terme (Allemagne), puis grand export à moyen terme (Japon).
* **Limites et prochaines pistes :** Données datées de 2017 (hors effets post-Brexit et évolutions tarifaires récentes) et absence de critères réglementaires. Prochaines pistes : auditer les droits de douane, normes sanitaires et prix concurrentiels locaux sur les 7 marchés de la shortlist.

---

<a id="projet-12"></a>
### Projet 12 — Détectez des faux billets avec Python (ONCFM)

**Dossier du dépôt :** `Projet_12_Détectez_des_faux_billets_avec_Python`  
**Catégorie :** Machine Learning supervisé et Industrialisation  
**Outils :** Python, Pandas, Scikit-learn (Régression Linéaire, Régression Logistique, Random Forest, KNN, K-Means), Joblib, Streamlit, PowerPoint

* **Contexte et besoin métier :** Concevoir et déployer un outil de détection automatisée capable de distinguer vrais et faux billets à partir de six mesures géométriques prises au scanner, avec un impératif métier prioritaire : minimiser les faux positifs (faux billets validés à tort comme authentiques).
* **Données (sources, qualité, limites) :** Jeu de données `billets.csv` regroupant 1 500 billets (1 000 authentiques soit 66,7 %, 500 faux soit 33,3 %, 0 doublon) décrits par 6 dimensions (`diagonal`, `height_left`, `height_right`, `margin_low`, `margin_up`, `length`). Présence de 37 valeurs manquantes (2,47 %) uniquement sur `margin_low`, corrigées par imputation statistique.
* **Démarche (choix, outils, étapes) :** Analyse exploratoire mettant en évidence le pouvoir discriminant de `length` et `margin_low` ; imputation des valeurs manquantes par régression linéaire multiple entraînée sur les 5 autres mesures (`length` expliquant à elle seule $R^2 = 44{,}5\%$). Séparation 80/20 (1 200 entraînement / 300 test), standardisation (`StandardScaler`) et mise en compétition de 4 algorithmes : K-Means ($k = 2$), KNN ($k = 5$), Random Forest (100 arbres) et Régression Logistique. Sérialisation du pipeline gagnant (`Joblib`) et déploiement dans une application web **Streamlit** (glisser-déposer CSV, probabilités calibrées, export des résultats).
* **Résultats, impact et recommandations :** La **Régression Logistique** devance Random Forest et KNN (98,33 %) ainsi que K-Means (écarté en zone frontière) avec **99,0 % de précision** (297/300), **98 % de spécificité** (seulement 2 faux positifs et 1 faux négatif) et un **ROC AUC de 0,9995**. L'application Streamlit offre aux opérateurs non techniques un outil léger, explicable et prêt à l'emploi.
* **Limites et prochaines pistes :** Le pipeline de production suppose des fichiers complets en entrée. Prochaines pistes : intégrer un `IterativeImputer` directement dans le pipeline sérialisé, ajuster le seuil de décision au-dessus de 0,5 pour tendre vers zéro faux positif et suivre la dérive face aux nouvelles contrefaçons.

---

<a id="projet-13"></a>
### Projet 13 — Pilotez un projet data augmenté avec l'IA et créez votre portfolio de professionnel (Bottleneck IA)

**Dossier du dépôt :** `Projet_13_Pilotez_un_projet_data_augmenté_avec_l'IA_et_créez_votre_portfolio_de_professionnel`  
**Catégorie :** Data Quality, Machine Learning non supervisé et Pilotage de projet IA  
**Outils :** Python, Pandas, Pandera, YData Profiling, Scikit-learn (K-Means, DBSCAN, ACP), Plotly, Matplotlib, Git, `venv`

* **Contexte et besoin métier :** Industrialiser le pipeline analytique du Projet 6 (caviste e-commerce Bottleneck) afin de fiabiliser automatiquement le croisement ERP/Web avant tout calcul de KPIs (chiffre d'affaires, marges, stocks), puis segmenter le catalogue par Machine Learning pour prioriser réapprovisionnements et plans de déstockage.
* **Données (sources, qualité, limites) :** 3 fichiers Excel sources (`erp.xlsx` : 825 lignes, `web.xlsx` : 1 513 lignes, `liaison.xlsx` : 825 lignes) comportant des anomalies métier réelles (prix/stocks/marges négatifs, incohérences statut/stock, lignes sans SKU, doublons `attachment` et 3 lignes orphelines silencieuses réintroduites lors de la fusion).
* **Démarche (choix, outils, étapes) :** Cadrage par cahier des charges fonctionnel, backlog, Kanban et registre des risques dans un environnement Python isolé (`venv`, `requirements.txt`, Git). Conduite de deux benchmarks critiques documentés :
  1. **Data Quality :** comparaison de YData Profiling ($0{,}97\text{ s}$, aveugle aux règles métier croisées et déprécié) face à **Pandera** (retenu : exécution 100 % locale en $< 0{,}1\text{ s}$, schémas stricts pré et post-fusion incluant la vérification mathématique `ca_par_article = price * total_sales`).
  2. **Clustering :** standardisation (`StandardScaler` sur prix, ventes, stock, taux de marge) et comparaison **K-Means** ($k = 2$ à $8$) face à **DBSCAN** (écarté car fusionnant 92 % du catalogue dans un bloc unique), validée par une ACP et son cercle des corrélations. Conception d'un atelier d'acculturation métier de 45 minutes.
* **Résultats, impact et recommandations :** 100 % des anomalies critiques interceptées automatiquement avec export de rapports Excel dédiés aux équipes ERP et Web, dont 3 lignes orphelines bloquées par le contrat post-fusion. **K-Means ($k = 3$)** (Silhouette $0{,}377$ ; Davies-Bouldin $0{,}908$ ; $0{,}31\text{ s}$ ; ACP expliquant $77{,}2\%$ de variance sur 2 axes : $45{,}5\%$ Volume/Prix et $31{,}7\%$ Rentabilité/Immobilisation) structure le catalogue en 3 segments réinjectés dans l'export métier :
  * **Cœur de gamme (406 articles) :** prix moyen 17,00 €, marge 61,51 %, 71 082 € soit 49,5 % du CA — sécuriser les ruptures en priorité.
  * **Premium haute marge (280 articles) :** prix moyen 51,57 €, marge 62,87 %, stock maîtrisé (7,75 u.), 61 949 € — développer le cross-selling.
  * **Surstock critique Champagnes (27 références) :** prix moyen 64,13 €, stock moyen 108,22 u., marge 39,90 %, 10 649 € — lancer un plan de déstockage ciblé.
* **Limites et prochaines pistes :** Photographie statique sans historique de saisonnalité. Prochaines pistes : planifier l'exécution mensuelle du pipeline Pandera sur les nouveaux exports et intégrer la rotation temporelle dans les alertes de stock.

## 4. Système de veille métier et technologique

Dans un écosystème Data et IA en évolution constante, j'ai mis en place un dispositif structuré de veille technologique et méthodologique fondé sur une démarche critique, sourcée et validée par expérimentation locale (POC).

* **Axes surveillés :** Qualité et contrats de données (Data Quality), Modern Data Stack (Snowflake, dbt), Machine Learning et interprétabilité, IA générative appliquée à l'analyse de données (productivité code, génération de tests, documentation) et Business Intelligence.
* **Sources fiables mobilisées :** Documentations officielles (Pandas, Scikit-learn, Pandera, dbt, Snowflake, Power BI, Streamlit), dépôts et journaux de versions GitHub (suivi des dépréciations et compatibilités Python), benchmarks techniques et retours d'expérience communautaires.
* **Grille d'arbitrage systématique (6 critères) :** Chaque solution identifiée est évaluée selon sa couverture fonctionnelle, sa robustesse face aux biais, son temps d'exécution, sa reproductibilité (`venv`, `requirements.txt`, versioning Git), sa sécurité/conformité RGPD (exécution locale sans exposition de données sensibles vers une API externe) et sa maintenabilité long terme.
* **Gouvernance de l'IA générative :** Les assistants IA sont mobilisés comme accélérateurs (cadrage, tests comparatifs, génération de structures et de code) sous contrôle humain strict, avec exécution locale, vérification chiffrée systématique et traçabilité complète des choix retenus ou écartés.

| Besoin analysé | Solutions comparées | Constats issus de la veille et du POC | Décision retenue |
| :--- | :--- | :--- | :--- |
| **Automatisation Data Quality** *(Projet 13)* | YData Profiling vs Pandera *(alternative légère à Great Expectations)* | YData génère un rapport visuel en $0{,}97\text{ s}$ mais ignore les règles métier croisées, dépend de `pkg_resources` et affiche une dépréciation officielle. Pandera exécute des contrats pré/post-fusion en $< 0{,}1\text{ s}$, 100 % en local, activement maintenu (compatible Polars/PySpark). | **Pandera retenu** en pipeline ; YData réservé à l'exploration ponctuelle. |
| **Segmentation catalogue ML** *(Projet 13)* | K-Means vs DBSCAN *(+ validation ACP)* | DBSCAN produit un score de Silhouette trompeur ($0{,}612$ à `eps = 1.5`) en regroupant 92 % du catalogue dans un seul bloc. K-Means ($k = 3$) optimise coude, Silhouette ($0{,}377$) et Davies-Bouldin ($0{,}908$) en $0{,}31\text{ s}$. | **K-Means ($k = 3$) retenu** avec interprétation par cercle des corrélations ACP. |
| **Détection de fraude binaire** *(Projet 12)* | K-Means vs KNN vs Random Forest vs Régression Logistique | K-Means est insuffisant en zone frontière (18 erreurs). La Régression Logistique surclasse KNN et Random Forest (98,33 %) tout en restant légère, explicable et calibrée en probabilités. | **Régression Logistique retenue** (99,0 %, ROC AUC 0,9995) et déployée sous Streamlit. |

## 5. Bilan de montée en compétences sur le référentiel Data Analyst

| Pilier du référentiel | Niveau de maîtrise atteint | Projets preuves associés |
| :--- | :--- | :--- |
| **Bases de données, Cloud, SQL & RGPD** | **Autonome** — Modélisation 1-N et 3FN, SQL avancé (`CTE`, Window Functions, `UNPIVOT`), architecture Snowflake/dbt 4 couches, anonymisation et audit RGPD | Projets 3 *(`dbcontrats`)*, 5 *(Laplace Immo)*, 8 *(OpenClassrooms/INSEE)* |
| **Préparation, Agrégation & Data Quality** | **Autonome** — Nettoyage multi-sources Python, imputation statistique, contrats de données Pandera pré/post-fusion, rapports Excel d'anomalies | Projets 4 *(FAO)*, 6 & 13 *(Bottleneck)*, 12 *(ONCFM)* |
| **Business Intelligence & DataViz** | **Autonome** — Blueprint fonctionnel, Power Query, DAX, modèles en étoile, dashboards interactifs multi-échelles, visuel Gantt, restitutions COMEX | Projets 2 *(Le Grand Marché)*, 7 *(Power BI)*, 10 *(Drink Water For All)* |
| **Statistiques avancées & Machine Learning** | **Autonome** — Séries temporelles, tests non paramétriques (Spearman, Kruskal-Wallis, Gini, Pareto), ACP, CAH Ward, K-Means vs DBSCAN, classification supervisée, déploiement Streamlit | Projets 9 *(Lapage)*, 11 *(La Poule qui Chante)*, 12 *(ONCFM)*, 13 *(Bottleneck)* |
| **Pilotage de projet, Veille & Posture Consultant** | **Opérationnel** — Cahier des charges, backlog, Kanban, registre des risques, veille technologique comparative documentée, formation des équipes métier | Projets 10 *(DWFA)*, 11 *(La Poule qui Chante)*, 12 *(ONCFM)*, 13 *(Bottleneck)* |
