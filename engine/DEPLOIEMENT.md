# SUNU ÉDUC — préparation du déploiement

Le moteur actuel est un prototype local, non destiné à une exposition publique.

## Validation locale

```sh
python -m pip install -r engine/requirements-documents.txt
python -m unittest discover -s engine -v
python engine/server.py
```

Ouvrir http://127.0.0.1:8765 sur la machine qui exécute le serveur. Les appels IA restent désactivés par défaut. Ne pas ouvrir le port 8765 sur Internet.

## Essai sans API payante

Dans l’interface locale, rechercher un mot dans un document de démonstration,
puis préparer les extraits. Choisir un parcours, une discipline, un niveau et
le type « Fiche pédagogique », en français ou en arabe. Cliquer sur « Créer
un brouillon local », relire et modifier le résultat, puis télécharger le Word.

Ce mode propose une trame de séance, pas une leçon validée. Les extraits
restent sur la machine qui exécute le prototype. Aucun fournisseur IA n’est
appelé et aucun programme officiel n’est automatiquement vérifié.

## Conditions de publication

- Authentification et autorisation par utilisateur, sessions sécurisées.
- Serveur applicatif adapté à la production, HTTPS et contrôle des origines.
- Quotas, limites de concurrence, isolation des parseurs documentaires et journalisation sans contenu privé.
- Clés IA exclusivement côté serveur, budget plafonné et autorisation préalable.
- Tests navigateur Android/iOS, tests de sécurité et validation pédagogique.

GitHub Pages peut servir les pages statiques mais ne peut pas exécuter ce serveur Python. Aucun hébergement payant ni appel IA ne doit être activé sans accord distinct.
