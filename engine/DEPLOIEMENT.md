# SUNU ÉDUC — préparation du déploiement

Le moteur actuel est un prototype local, non destiné à une exposition publique.

## Validation locale

```sh
python -m pip install -r engine/requirements-documents.txt
python -m unittest discover -s engine -v
python engine/server.py
```

Ouvrir http://127.0.0.1:8765 sur la machine qui exécute le serveur. Les appels IA restent désactivés par défaut. Ne pas ouvrir le port 8765 sur Internet.

## Conditions de publication

- Authentification et autorisation par utilisateur, sessions sécurisées.
- Serveur applicatif adapté à la production, HTTPS et contrôle des origines.
- Quotas, limites de concurrence, isolation des parseurs documentaires et journalisation sans contenu privé.
- Clés IA exclusivement côté serveur, budget plafonné et autorisation préalable.
- Tests navigateur Android/iOS, tests de sécurité et validation pédagogique.

GitHub Pages peut servir les pages statiques mais ne peut pas exécuter ce serveur Python. Aucun hébergement payant ni appel IA ne doit être activé sans accord distinct.
