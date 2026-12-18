# Coach English PRO MAX — bot Telegram + site web (V7.0)

Créé par **DAX - @Danajos**. Un seul programme (`python bot.py`) lance :
- le **bot Telegram** (révision, examens /20, verbes difficiles, classements, voix) ;
- le **site web** (mêmes contenus, comptes avec pseudo + mot de passe) ;
- une **base de données commune** : mêmes points, classements et verbes difficiles.

Fichiers : `bot.py` (Telegram), `web.py` + `templates.py` + `assets.py` (site), `core.py` (verbes, règles, base).

## Déploiement sur Render (gratuit)
1. Dépose tous les fichiers sur GitHub. Service **Web Service**, Build : `pip install -r requirements.txt`, Start : `python bot.py`.
2. **Base persistante (important)** : sur Render gratuit le disque est effacé à chaque redéploiement. Crée une base gratuite sur https://neon.tech, copie l'adresse de connexion (`postgresql://...`) dans la variable `DATABASE_URL`. Les tables se créent seules.
3. Variables d'environnement : `BOT_TOKEN`, `DATABASE_URL`, `SECRET_KEY`, `ADMIN_IDS` (phrase longue aléatoire). `CREATOR_NAME` est « DAX - @Danajos » par défaut.
4. L'adresse du service Render (`https://xxx.onrender.com`) est le site. Elle apparaît aussi dans `/about` et `/help` du bot.
5. **UptimeRobot** : surveille `https://xxx.onrender.com/healthz`, toutes les 5 minutes.

Ancien `user_data.json` : si `DATA_FILE` existe et que la base est vide, il est importé automatiquement une fois.

## Lier Telegram et site
Dans le bot : `/lier` (ou bouton « Lier mon compte au site ») donne un code valable 10 minutes. Sur le site, connecté : page `/lier`, saisir le code. Les points, records et verbes difficiles des deux comptes sont additionnés en un seul profil (opération définitive, un seul pseudo de connexion ensuite).

## Mot de passe oublié
- **Compte lié à Telegram :** `/motdepasse` dans le bot donne un code (10 min). Sur le site, page « Mot de passe oublié » : pseudo + code + nouveau mot de passe.
- **Par l'administrateur :** ajoute la variable `ADMIN_IDS` (ton identifiant Telegram, obtenu avec `/monid` ; plusieurs séparés par des virgules). Puis `/reset pseudo` donne un mot de passe temporaire, à transmettre en privé. La personne le change dans « Mon compte ».
- `/joueurs` (administrateur) : nombre d'inscrits (Telegram, site, liés), actifs de la semaine, et liste classée par points, 20 par page (`/joueurs 2`...).
- Changer un mot de passe déconnecte les autres appareils du compte.

## Notes
- Pseudos publics : le prénom Telegram et le pseudo du site apparaissent dans les classements.
- Pas d'e-mail : un mot de passe oublié ne se récupère pas. Un compte site peut être lié à un seul profil Telegram.
- Tests : `python test_bot.py`, `python test_web.py`, `python test_pg.py`.

## Droits
© DAX - @Danajos. Tous droits réservés. Affiché sur le site (pied de page, À propos) et dans le bot (/about, /help).
