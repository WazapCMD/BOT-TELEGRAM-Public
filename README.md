# ⚡ WAZAP BOT ULTRA-MAX v4.0

> **Userbot Telegram Haute Performance & Suite d'Enquête OSINT Cyber**

---


### 1. 🖥️ Côté Console / CMD (Hacker UI Pro)
- **Bannière ASCII WAZAP BOT** refaite à la perfection avec rendu en blocs Cyberpunk et dégradé de couleurs Violet & Cyan néon.
- **Tableau de bord de démarrage interactif** affichant l'état des modules, l'ID Admin lié, l'API et les specs.
- **Moteur de Logs enrichi** : Horodatage précis, statuts colorés `[✦ INFO]`, `[✔ SUCCÈS]`, `[⚡ COMMANDE]`, `[📥 SAVE]`, `[🕵 OSINT]`, `[⚠ ATTENTION]`.
- **Compteur de requêtes & statistiques temps réel** côté terminal.

---

### 2. 📱 Côté Telegram (Interface Visuelle Ultime)
- **Barre de progression dynamique en direct** lors des téléchargements et des envois :
  ```
  ⚡ 📥 Téléchargement WAZAP
  ┌ [▰▰▰▰▰▰▱▱▱▱] 65.4%
  ├ 🚀 Vitesse : 4.82 MB/s
  ├ 📦 Volume : 45.2 MB / 69.1 MB
  ├ ⏱️ Temps restant : 5s
  └ ⏳ Écoulé : 9s
  ```
- **Gestion intelligente du FloodWait** : Pause automatique et reprise sans crash.
- **Détection automatique de type de média** (Vidéos, Photos, Documents, Audios, Vocaux, Animations).
- **Rapports soignés avec badges & typographie premium**.

---

### 3. 🕵️ Arsenal de Commandes OSINT

| Commande | Syntaxe | Description & Action |
| :--- | :--- | :--- |
| **Profil Telegram** | `/osint_user [@pseudo ou ID]` | Data Center (DC), badges vérifiés/scam/fake, estimation de l'année de création du compte, bio, nombre de photos. |
| **Sherlock Web** | `/osint_search [pseudo]` | Scan asynchrone ultra-rapide sur **20+ plateformes** (GitHub, Instagram, Twitter/X, Reddit, TikTok, Steam, Twitch, YouTube, etc.). |
| **Géolocalisation IP** | `/osint_ip [adresse_ip]` | Pays, Ville, FAI/ISP, ASN, Coordonnées GPS, détection Proxy / VPN / Datacenter et lien Google Maps. |
| **Audit DNS & Infra** | `/osint_domain [domaine]` | Résolution DNS complète (A, MX, NS, TXT) via Cloudflare DoH. |
| **Audit Sécurité Web** | `/osint_headers [url]` | Analyse des en-têtes HTTP de sécurité (HSTS, CSP, X-Frame-Options, CORS, serveur exposé). |
| **Analyse Téléphone** | `/osint_phone [numéro]` | Détection pays, format standardisé E.164 et dork de recherche de fuites de données. |
| **Analyse Email** | `/osint_mail [email]` | Vérification du format, détection d'adresses temporaires/jetables et lien HaveIBeenPwned. |

---

### 4. ⚡ Utilitaires Pratiques

- `/save [lien]` : Sauvegarde de médias depuis n'importe quel canal public ou privé (`t.me/c/...`).
- `/unshorten [url]` : Dérouleur d'URLs raccourcies pour inspecter la destination finale (anti-phishing).
- `/ping` : Mesure la latence en millisecondes avec les serveurs Telegram.
- `/sysinfo` ou `/stats` : Tableau de bord de santé de votre machine (CPU, RAM, Disque, Uptime, total commandes).
- `/id` : Identifiants Telegram complets (votre ID, chat ID, ID du message cité).
- `/calc [expression]` : Calculatrice mathématique intégrée.
- `/purge [n]` : Supprime vos N derniers messages dans la discussion.
- `/help` : Centre de contrôle et menu d'aide centralisé.

---

## 🚀 Installation & Lancement

### 1. Cloner ou ouvrir le dossier
Placez-vous dans le répertoire :
```bash
git clone https://github.com/WazapCMD/BOT-TELEGRAM-Public.git
cd BOT-TELEGRAM-Public
```

### 2. Configurer vos identifiants
Copiez `.env.example` en `.env` puis remplissez :
- `API_ID` et `API_HASH` : sur https://my.telegram.org (API development tools)
- `ADMIN_ID` : votre ID Telegram (le seul compte autorisé à lancer les commandes)

> ⚠️ Ne publiez jamais votre `.env` ni le fichier `*.session` : ils donnent accès à votre compte.

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Lancer le bot
- **Sous Windows** : Double-cliquez simplement sur `run.bat` ou lancez :
  ```bash
  python wazap_bot.py
  ```
- **Sous Linux / Mac** :
  ```bash
  python3 wazap_bot.py
  ```
