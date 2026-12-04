# SUNU ÉDUC — préparation du déploiement

Le moteur actuel est un prototype local, non destiné à une exposition publique.

## Validation locale

```sh
python -m pip install -r engine/requirements-documents.txt
python -m unittest discover -s engine -v
python engine/server.py
```

Ouvrir http://127.0.0.1:8765 sur la machine qui exécute le serveur. Les appels IA restent désactivés par défaut. Ne pas ouvrir le port 8765 sur Internet.

## Essai gratuit du moteur local

Choisir « Fiche pédagogique », puis le français ou l’arabe, le parcours,
la discipline et le niveau. Si un document de démonstration est disponible,
y chercher un passage et cliquer sur « Préparer les extraits pour la
production ». Choisir « Créer un brouillon local », relire et télécharger le Word.

Le brouillon est une trame à valider par l’enseignant. Le mode local n’utilise
ni la recherche web ni le fournisseur IA, et ne certifie aucun alignement
sur un programme officiel. Si un code d’accès local est configuré, le demander
à la personne qui administre le prototype.

## Conditions de publication

- Authentification et autorisation par utilisateur, sessions sécurisées.
- Serveur applicatif adapté à la production, HTTPS et contrôle des origines.
- Quotas, limites de concurrence, isolation des parseurs documentaires et journalisation sans contenu privé.
- Clés IA exclusivement côté serveur, budget plafonné et autorisation préalable.
- Tests navigateur Android/iOS, tests de sécurité et validation pédagogique.

GitHub Pages peut servir les pages statiques mais ne peut pas exécuter ce serveur Python. Aucun hébergement payant ni appel IA ne doit être activé sans accord distinct.

## Livraison progressive

- LE PÉDAGOGIQUES : interface statique, recherche externe et préparation manuelle assistée. Ne pas présenter cette version comme un moteur IA intégré.
- SUNU ÉDUC : moteur Python de recherche et production, à héberger séparément après validation des conditions de publication.

## Critères de réception du pilote

- Vérifier l'ouverture de l'interface sur Android, iOS et ordinateur.
- Vérifier la recherche en arabe et français, l'impression et la sauvegarde locale.
- Pour le moteur complet, vérifier le contrôle d'accès, la recherche documentaire, le consentement et l'export DOCX.
- Confirmer les résultats CI du dernier commit avant publication.
- Aucun document personnel ni clé API dans le dépôt public.

Les URL publiques doivent être vérifiées avant annonce. La disponibilité de GitHub Pages ne démontre pas celle du moteur Python.
