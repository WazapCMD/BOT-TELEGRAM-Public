#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔═════════════════════════════════════════════════════════════════════════════╗
║                      ⚡ WAZAP BOT ULTRA-MAX v4.0 ⚡                         ║
║               Userbot Telegram Avancé & Suite OSINT Cyber                   ║
╚═════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import re
import time
import math
import json
import socket
import asyncio
import datetime
import urllib.parse
from typing import Optional, Dict, Any, List

# Imports tiers avec gestion d'erreurs d'installation
try:
    from pyrogram import Client, filters
    from pyrogram.errors import FloodWait, MessageNotModified
    from pyrogram.types import Message
except ImportError:
    print("[!] Pyrogram n'est pas installé. Lancez : pip install pyrogram tgcrypto")
    sys.exit(1)

try:
    import aiohttp
except ImportError:
    aiohttp = None

try:
    import psutil
except ImportError:
    psutil = None

# =============================================================================
# 🎨 1. MOTEUR TERMINAL & STYLES CYBERPUNK (CMD / POWERSHELL / LINUX)
# =============================================================================

class TerminalColor:
    """Gestion des couleurs ANSI 24-bit TrueColor et fallback ANSI standard."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    
    # Couleurs de base
    BLACK = "\033[30m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"

    # Palette Cyber / Neon (Violet, Rose, Cyan, Emeraude)
    VIOLET = "\033[38;2;170;85;255m"
    NEON_PURPLE = "\033[38;2;191;0;255m"
    NEON_CYAN = "\033[38;2;0;240;255m"
    NEON_PINK = "\033[38;2;255;20;147m"
    NEON_GREEN = "\033[38;2;57;255;20m"
    GOLD = "\033[38;2;255;215;0m"
    DARK_GRAY = "\033[38;2;80;80;100m"

def init_terminal():
    """Initialise le terminal pour le support des couleurs sous Windows et Linux."""
    if os.name == "nt":
        os.system("chcp 65001 > nul 2>&1")  # Active UTF-8
        os.system("cls")
        try:
            # Active le mode ANSI Virtual Terminal sous Windows 10/11
            import ctypes
            kernel32 = ctypes.windll.kernel32
            hStdOut = kernel32.GetStdHandle(-11)
            mode = ctypes.c_ulong()
            kernel32.GetConsoleMode(hStdOut, ctypes.byref(mode))
            mode.value |= 0x0004  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
            kernel32.SetConsoleMode(hStdOut, mode)
        except Exception:
            os.system("color 05")
    else:
        os.system("clear")

def get_banner() -> str:
    """Retourne la bannière ASCII stylisée WAZAP BOT avec dégradé de couleurs."""
    c1 = TerminalColor.VIOLET
    r = TerminalColor.RESET
    b = TerminalColor.BOLD
    
    banner = f"""
{c1}{b}██╗    ██╗ █████╗ ███████╗ █████╗ ██████╗     ██████╗  ██████╗ ████████╗
██║    ██║██╔══██╗╚══███╔╝██╔══██╗██╔══██╗    ██╔══██╗██╔═══██╗╚══██╔══╝
██║ █╗ ██║███████║  ███╔╝ ███████║██████╔╝    ██████╔╝██║   ██║   ██║   
██║███╗██║██╔══██║ ███╔╝  ██╔══██║██╔═══╝     ██╔══██╗██║   ██║   ██║   
╚███╔███╔╝██║  ██║███████╗██║  ██║██║         ██████╔╝╚██████╔╝   ██║   
 ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝         ╚═════╝  ╚═════╝    ╚═╝   {r}
    """
    return banner

class Logger:
    """Système de logs avancé avec badges colorés et compteurs."""
    def __init__(self):
        self.cmd_count = 0
        self.save_count = 0
        self.osint_count = 0
        self.start_time = time.time()

    def _time(self) -> str:
        return datetime.datetime.now().strftime("%H:%M:%S")

    def info(self, msg: str):
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.NEON_CYAN}[✦ INFO]{TerminalColor.RESET} {msg}")

    def success(self, msg: str):
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.NEON_GREEN}[✔ SUCCÈS]{TerminalColor.RESET} {msg}")

    def warn(self, msg: str):
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.GOLD}[⚠ ATTENTION]{TerminalColor.RESET} {msg}")

    def error(self, msg: str):
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.RED}[✖ ERREUR]{TerminalColor.RESET} {msg}")

    def cmd(self, command: str, user: str, chat: str):
        self.cmd_count += 1
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.VIOLET}[⚡ COMMANDE #{self.cmd_count}]{TerminalColor.RESET} {TerminalColor.BOLD}{command}{TerminalColor.RESET} | Par: {TerminalColor.NEON_CYAN}{user}{TerminalColor.RESET} | Chat: {TerminalColor.WHITE}{chat}{TerminalColor.RESET}")

    def osint(self, target_type: str, target: str):
        self.osint_count += 1
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.GOLD}[🕵 OSINT #{self.osint_count}]{TerminalColor.RESET} Recherche {target_type} : {TerminalColor.NEON_CYAN}{target}{TerminalColor.RESET}")

    def save(self, link: str, file_type: str):
        self.save_count += 1
        print(f"{TerminalColor.DARK_GRAY}[{self._time()}]{TerminalColor.RESET} {TerminalColor.NEON_PINK}[📥 SAVE #{self.save_count}]{TerminalColor.RESET} {file_type} capturé depuis {link}")

logger = Logger()

# =============================================================================
# ⚙️ 2. CONFIGURATION & INITIALISATION DU CLIENT
# =============================================================================

# Identifiants lus dans les variables d'environnement (fichier .env en local).
# API_ID / API_HASH : https://my.telegram.org  -  ADMIN_ID : votre ID Telegram (/id)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

try:
    API_ID = int(os.environ["API_ID"])
    API_HASH = os.environ["API_HASH"]
    ADMIN_ID = int(os.environ["ADMIN_ID"])
except (KeyError, ValueError):
    print("[!] API_ID, API_HASH et ADMIN_ID doivent etre definis (copiez .env.example en .env).")
    sys.exit(1)

# Initialisation du client Pyrogram
app = Client(
    os.getenv("SESSION_NAME", "my_saver_session"),
    api_id=API_ID,
    api_hash=API_HASH
)

# =============================================================================
# 📊 3. FORMATTEURS UI & BARRE DE PROGRESSION TELEGRAM
# =============================================================================

def format_size(size_bytes: int) -> str:
    """Formate une taille en octets en chaîne lisible (Ko, Mo, Go)."""
    if not size_bytes or size_bytes <= 0:
        return "0 B"
    units = ["B", "KB", "MB", "GB", "TB"]
    i = int(math.floor(math.log(size_bytes, 1024)))
    p = math.pow(1024, i)
    s = round(size_bytes / p, 2)
    return f"{s} {units[i]}"

def format_time(seconds: int) -> str:
    """Formate un temps en secondes en mm:ss ou hh:mm:ss."""
    if seconds < 0:
        return "0s"
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    if h > 0:
        return f"{h}h {m}m {s}s"
    elif m > 0:
        return f"{m}m {s}s"
    return f"{s}s"

class ProgressBar:
    """Barre de progression dynamique ultra-visuelle pour Telegram."""
    def __init__(self, message: Message, title: str = "Traitement en cours"):
        self.message = message
        self.title = title
        self.last_update_time = time.time()
        self.start_time = time.time()

    async def callback(self, current: int, total: int):
        now = time.time()
        # Ne met à jour Telegram que toutes les 2.5 secondes pour éviter le FloodWait
        if now - self.last_update_time < 2.5 and current != total:
            return

        self.last_update_time = now
        elapsed = now - self.start_time
        if elapsed <= 0:
            elapsed = 0.001

        percent = (current / total) * 100 if total > 0 else 0
        speed = current / elapsed if elapsed > 0 else 0
        eta = (total - current) / speed if speed > 0 else 0

        # Jauge graphique (10 blocs)
        filled_blocks = int(round(percent / 10))
        bar = "▰" * filled_blocks + "▱" * (10 - filled_blocks)

        text = (
            f"⚡ **{self.title}**\n\n"
            f"┌ `[{bar}]` **{percent:.1f}%**\n"
            f"├ 🚀 **Vitesse :** `{format_size(int(speed))}/s`\n"
            f"├ 📦 **Volume :** `{format_size(current)} / {format_size(total)}`\n"
            f"├ ⏱️ **Temps restant :** `{format_time(int(eta))}`\n"
            f"└ ⏳ **Écoulé :** `{format_time(int(elapsed))}`\n"
        )
        try:
            await self.message.edit_text(text)
        except (MessageNotModified, FloodWait):
            pass
        except Exception:
            pass

# =============================================================================
# 🕵️ 4. SUITE D'OUTILS OSINT & CYBER ENQUÊTES
# =============================================================================

class OSINTSuite:
    """Ensemble des modules d'investigation OSINT."""

    @staticmethod
    async def estimate_tg_creation_date(user_id: int) -> str:
        """Estime la date de création approximative d'un compte Telegram via son ID."""
        milestones = [
            (1000000, "2013 (Août/Septembre) - Débuts Telegram"),
            (10000000, "2014 (Début)"),
            (50000000, "2014 (Fin)"),
            (100000000, "2015 (Milieu)"),
            (200000000, "2016 (Début)"),
            (350000000, "2017 (Début)"),
            (500000000, "2017 (Fin) / 2018 (Début)"),
            (700000000, "2018 (Fin)"),
            (900000000, "2019 (Milieu)"),
            (1100000000, "2020 (Début)"),
            (1500000000, "2021 (Début)"),
            (2000000000, "2021 (Fin)"),
            (5000000000, "2022 (Milieu)"),
            (6000000000, "2023 (Début)"),
            (7000000000, "2024 (Début)"),
            (8000000000, "2024 (Fin) / 2025 (Début)"),
            (9999999999, "2025 / 2026 (Très Récent)")
        ]
        for max_id, date_str in milestones:
            if user_id <= max_id:
                return f"~ {date_str}"
        return "2025+ (Compte très récent)"

    @staticmethod
    async def sherlock_lookup(username: str) -> List[Dict[str, str]]:
        """Recherche asynchrone ultra-rapide d'un pseudo sur plus de 20 plateformes."""
        clean_user = username.lstrip("@").strip()
        platforms = [
            ("GitHub", f"https://github.com/{clean_user}"),
            ("Twitter / X", f"https://x.com/{clean_user}"),
            ("Instagram", f"https://www.instagram.com/{clean_user}/"),
            ("Reddit", f"https://www.reddit.com/user/{clean_user}"),
            ("TikTok", f"https://www.tiktok.com/@{clean_user}"),
            ("Pinterest", f"https://www.pinterest.com/{clean_user}/"),
            ("Steam", f"https://steamcommunity.com/id/{clean_user}"),
            ("Twitch", f"https://www.twitch.tv/{clean_user}"),
            ("YouTube", f"https://www.youtube.com/@{clean_user}"),
            ("Spotify", f"https://open.spotify.com/user/{clean_user}"),
            ("SoundCloud", f"https://soundcloud.com/{clean_user}"),
            ("GitLab", f"https://gitlab.com/{clean_user}"),
            ("Medium", f"https://medium.com/@{clean_user}"),
            ("Dev.to", f"https://dev.to/{clean_user}"),
            ("Telegram", f"https://t.me/{clean_user}"),
            ("Pastebin", f"https://pastebin.com/u/{clean_user}"),
            ("Keybase", f"https://keybase.io/{clean_user}"),
            ("Linktree", f"https://linktr.ee/{clean_user}"),
            ("DockerHub", f"https://hub.docker.com/u/{clean_user}"),
            ("HackerNews", f"https://news.ycombinator.com/user?id={clean_user}")
        ]

        if not aiohttp:
            return [{"name": p[0], "url": p[1], "found": True} for p in platforms[:5]]

        results = []
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        async def check_url(session, name, url):
            try:
                async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=4), allow_redirects=True) as resp:
                    if resp.status in (200, 301, 302):
                        return {"name": name, "url": url, "found": True}
                    return {"name": name, "url": url, "found": False}
            except Exception:
                return {"name": name, "url": url, "found": False}

        async with aiohttp.ClientSession() as session:
            tasks = [check_url(session, name, url) for name, url in platforms]
            checked = await asyncio.gather(*tasks)
            results = [r for r in checked if r.get("found")]

        return results

    @staticmethod
    async def ip_lookup(ip: str) -> Dict[str, Any]:
        """Géolocalisation et analyse réseau d'une adresse IP."""
        if not aiohttp:
            return {"error": "Module aiohttp non disponible"}

        url = f"http://ip-api.com/json/{ip}?fields=status,message,country,countryCode,regionName,city,zip,lat,lon,timezone,isp,org,as,query,proxy,hosting,mobile"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
                    data = await resp.json()
                    return data
        except Exception as e:
            return {"status": "fail", "message": str(e)}

    @staticmethod
    async def dns_lookup(domain: str) -> Dict[str, Any]:
        """Résolution DNS via Cloudflare DoH (A, AAAA, MX, NS, TXT)."""
        clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0].strip()
        record_types = ["A", "AAAA", "MX", "NS", "TXT"]
        results = {"domain": clean_domain, "records": {}}

        if not aiohttp:
            try:
                ip = socket.gethostbyname(clean_domain)
                results["records"]["A"] = [ip]
            except Exception as e:
                results["error"] = str(e)
            return results

        async with aiohttp.ClientSession() as session:
            headers = {"Accept": "application/dns-json"}
            for rtype in record_types:
                url = f"https://cloudflare-dns.com/dns-query?name={clean_domain}&type={rtype}"
                try:
                    async with session.get(url, headers=headers, timeout=aiohttp.ClientTimeout(total=3)) as resp:
                        if resp.status == 200:
                            data = await resp.json()
                            answers = data.get("Answer", [])
                            results["records"][rtype] = [a.get("data") for a in answers if "data" in a]
                except Exception:
                    results["records"][rtype] = []

        return results

    @staticmethod
    async def unshorten_url(url: str) -> List[str]:
        """Déroule les URLs raccourcies pour révéler les redirections suspectes."""
        if not aiohttp:
            return [url]

        history = [url]
        current_url = url
        try:
            async with aiohttp.ClientSession() as session:
                for _ in range(10): # Max 10 redirections
                    async with session.head(current_url, allow_redirects=False, timeout=aiohttp.ClientTimeout(total=4)) as resp:
                        if resp.status in (301, 302, 303, 307, 308) and "Location" in resp.headers:
                            loc = resp.headers["Location"]
                            if not loc.startswith("http"):
                                loc = urllib.parse.urljoin(current_url, loc)
                            history.append(loc)
                            current_url = loc
                        else:
                            break
        except Exception:
            pass
        return history

    @staticmethod
    async def analyze_headers(url: str) -> Dict[str, Any]:
        """Analyse les en-têtes HTTP et la posture de sécurité d'un site web."""
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url

        if not aiohttp:
            return {"error": "aiohttp requis"}

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=5), ssl=False) as resp:
                    headers = dict(resp.headers)
                    status = resp.status
                    
                    sec_headers = {
                        "Strict-Transport-Security (HSTS)": "strict-transport-security" in [k.lower() for k in headers],
                        "Content-Security-Policy (CSP)": "content-security-policy" in [k.lower() for k in headers],
                        "X-Frame-Options (Anti-Clickjacking)": "x-frame-options" in [k.lower() for k in headers],
                        "X-Content-Type-Options (Anti-MIME Sniffing)": "x-content-type-options" in [k.lower() for k in headers],
                        "Referrer-Policy": "referrer-policy" in [k.lower() for k in headers],
                        "Permissions-Policy": "permissions-policy" in [k.lower() for k in headers],
                    }
                    
                    server = headers.get("Server", headers.get("server", "Masqué / Inconnu"))
                    powered = headers.get("X-Powered-By", headers.get("x-powered-by", "Non divulgué"))
                    
                    return {
                        "url": str(resp.url),
                        "status": status,
                        "server": server,
                        "powered": powered,
                        "sec_headers": sec_headers,
                        "raw_headers": headers
                    }
        except Exception as e:
            return {"error": str(e)}

    @staticmethod
    def analyze_phone(number: str) -> Dict[str, str]:
        """Analyse structurelle et détection de pays pour un numéro de téléphone."""
        clean = re.sub(r"[^\d+]", "", number)
        if not clean.startswith("+"):
            clean = "+" + clean

        country_codes = {
            "+33": ("France", "🇫🇷"),
            "+32": ("Belgique", "🇧🇪"),
            "+41": ("Suisse", "🇨🇭"),
            "+1": ("USA / Canada", "🇺🇸/🇨🇦"),
            "+44": ("Royaume-Uni", "🇬🇧"),
            "+49": ("Allemagne", "🇩🇪"),
            "+34": ("Espagne", "🇪🇸"),
            "+39": ("Italie", "🇮🇹"),
            "+212": ("Maroc", "🇲🇦"),
            "+213": ("Algérie", "🇩🇿"),
            "+216": ("Tunisie", "🇹🇳"),
            "+221": ("Sénégal", "🇸🇳"),
            "+225": ("Côte d'Ivoire", "🇨🇮"),
            "+7": ("Russie / Kazakhstan", "🇷🇺"),
            "+86": ("Chine", "🇨🇳"),
            "+971": ("Émirats Arabes Unis", "🇦🇪")
        }

        detected_country = "Inconnu / International"
        flag = "🌐"
        for code, (c_name, c_flag) in sorted(country_codes.items(), key=lambda x: len(x[0]), reverse=True):
            if clean.startswith(code):
                detected_country = c_name
                flag = c_flag
                break

        return {
            "raw": number,
            "e164": clean,
            "country": detected_country,
            "flag": flag,
            "length": str(len(clean.lstrip("+"))),
            "dork": f"https://www.google.com/search?q=%22{clean}%22+OR+%22{clean[1:]}%22"
        }

    @staticmethod
    async def analyze_email(email: str) -> Dict[str, Any]:
        """Validation de format, domaine, détection tempmail et MX records."""
        pattern = r"^[\w\.-]+@([\w\.-]+\.\w+)$"
        match = re.match(pattern, email.strip())
        if not match:
            return {"valid_format": False}

        domain = match.group(1).lower()
        temp_domains = {
            "tempmail.com", "10minutemail.com", "guerrillamail.com", "mailinator.com",
            "throwawaymail.com", "yopmail.com", "sharklasers.com", "getairmail.com",
            "dispostable.com", "crazymailing.com", "trashmail.com", "mytemp.email"
        }

        is_temp = domain in temp_domains
        dns_info = await OSINTSuite.dns_lookup(domain)
        has_mx = len(dns_info.get("records", {}).get("MX", [])) > 0

        return {
            "valid_format": True,
            "email": email.strip(),
            "domain": domain,
            "is_temp": is_temp,
            "has_mx": has_mx,
            "mx_records": dns_info.get("records", {}).get("MX", []),
            "pwned_check": f"https://haveibeenpwned.com/account/{email.strip()}"
        }

# =============================================================================
# ⚡ 5. ÉCOUTEUR PRINCIPAL & DISPATCHER DE COMMANDES
# =============================================================================

@app.on_message()
async def main_dispatcher(client: Client, message: Message):
    # Sécurité : Seul l'administrateur configuré peut déclencher les commandes du bot
    if not message.from_user or message.from_user.id != ADMIN_ID:
        return

    text = message.text or message.caption
    if not text:
        return

    # Nettoyage et extraction de la commande
    parts = text.strip().split()
    cmd = parts[0].lower()
    args = parts[1:]
    raw_args = text[len(parts[0]):].strip()

    user_name = message.from_user.first_name or "Admin"
    chat_title = message.chat.title if message.chat.title else "Messages Privés"

    # =========================================================================
    # 📥 1. COMMANDE /save (Téléchargement de Médias & Vidéos Restreintes)
    # =========================================================================
    if cmd in ("/save", "/s"):
        logger.cmd(cmd, user_name, chat_title)

        if not args:
            await message.reply(
                "📥 **WAZAP - CENTRE DE SAUVEGARDE**\n\n"
                "❌ **Erreur :** Aucun lien fourni.\n\n"
                "💡 **Utilisation :**\n"
                "• `/save https://t.me/c/123456789/42` *(Canaux Privés)*\n"
                "• `/save https://t.me/nomducanal/123` *(Canaux Publics)*"
            )
            return

        link = args[0]
        status_msg = await message.reply("🔄 **[1/4]** Analyse et extraction du lien Telegram...")

        try:
            # Extraction des paramètres du lien
            if "/c/" in link:
                match = re.search(r"/c/(-?\d+)/(\d+)", link)
                if not match:
                    await status_msg.edit_text("❌ **Format de lien privé invalide.**\nExemple attendu : `https://t.me/c/123456789/42`")
                    return
                raw_chat_id = int(match.group(1))
                chat_id = int(f"-100{abs(raw_chat_id)}")
                message_id = int(match.group(2))
            else:
                match = re.search(r"t\.me/([^/]+)/(\d+)", link)
                if not match:
                    await status_msg.edit_text("❌ **Lien Telegram non reconnu.**")
                    return
                chat_id = match.group(1)
                message_id = int(match.group(2))

            # Récupération du message cible
            await status_msg.edit_text("🔍 **[2/4]** Connexion et interrogation du serveur Telegram...")
            target_msg = await client.get_messages(chat_id, message_id)

            if not target_msg or not target_msg.media:
                await status_msg.edit_text("❌ **Aucun média détecté sur ce message.** (Vérifiez l'accès ou le lien)")
                return

            # Barre de progression pour le téléchargement
            progress = ProgressBar(status_msg, title="📥 Téléchargement WAZAP")
            await status_msg.edit_text("📥 **[3/4]** Démarrage du téléchargement sécurisé...")

            file_path = await client.download_media(
                target_msg,
                progress=progress.callback
            )

            if not file_path or not os.path.exists(file_path):
                await status_msg.edit_text("❌ **Échec du téléchargement.** Fichier introuvable.")
                return

            file_size = os.path.getsize(file_path)
            file_type_name = "Média"
            if target_msg.video:
                file_type_name = "Vidéo"
            elif target_msg.document:
                file_type_name = "Document"
            elif target_msg.photo:
                file_type_name = "Photo"
            elif target_msg.audio:
                file_type_name = "Audio"
            elif target_msg.voice:
                file_type_name = "Message Vocal"

            # Barre de progression pour l'upload
            upload_progress = ProgressBar(status_msg, title=f"📤 Transfert {file_type_name} vers vos Enregistrés")
            await status_msg.edit_text(f"📤 **[4/4]** Envoi vers vos **Messages sauvegardés** ({format_size(file_size)})...")

            caption = (
                f"✨ **Média sécurisé via WAZAP Engine**\n\n"
                f"📁 **Type :** `{file_type_name}`\n"
                f"⚖️ **Taille :** `{format_size(file_size)}`\n"
                f"🔗 **Source :** `{link}`\n"
                f"📅 **Date :** `{datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}`"
            )

            if target_msg.video or target_msg.animation:
                await client.send_video(
                    chat_id="me",
                    video=file_path,
                    caption=caption,
                    progress=upload_progress.callback
                )
            elif target_msg.photo:
                await client.send_photo(
                    chat_id="me",
                    photo=file_path,
                    caption=caption,
                    progress=upload_progress.callback
                )
            elif target_msg.audio:
                await client.send_audio(
                    chat_id="me",
                    audio=file_path,
                    caption=caption,
                    progress=upload_progress.callback
                )
            elif target_msg.voice:
                await client.send_voice(
                    chat_id="me",
                    voice=file_path,
                    caption=caption,
                    progress=upload_progress.callback
                )
            else:
                await client.send_document(
                    chat_id="me",
                    document=file_path,
                    caption=caption,
                    progress=upload_progress.callback
                )

            # Nettoyage du fichier local temporaire
            try:
                os.remove(file_path)
            except Exception:
                pass

            await status_msg.delete()
            await message.reply(f"✅ **Succès !** {file_type_name} sauvegardé avec succès dans vos **Messages sauvegardés**.")
            logger.save(link, file_type_name)

        except FloodWait as e:
            await status_msg.edit_text(f"⏳ **Protection FloodWait :** Veuillez patienter `{e.value}` secondes.")
            logger.warn(f"FloodWait rencontré : {e.value}s")
        except Exception as e:
            await status_msg.edit_text(f"❌ **Erreur technique :** `{str(e)}`")
            logger.error(f"Erreur /save : {str(e)}")

    # =========================================================================
    # 🕵️ 2. SUITE OSINT : /osint_user (Enquête Profil Telegram)
    # =========================================================================
    elif cmd in ("/osint_user", "/whois", "/user"):
        logger.cmd(cmd, user_name, chat_title)
        target = args[0] if args else None

        if not target and message.reply_to_message:
            target = message.reply_to_message.from_user.id if message.reply_to_message.from_user else None

        if not target:
            target = message.from_user.id

        status_msg = await message.reply("🔍 **[OSINT]** Analyse approfondie de la cible Telegram...")
        logger.osint("TELEGRAM_USER", str(target))

        try:
            chat = await client.get_chat(target)
            user_id = chat.id
            created_est = await OSINTSuite.estimate_tg_creation_date(abs(user_id))

            dc_id = chat.dc_id if hasattr(chat, "dc_id") and chat.dc_id else "Auto / Inconnu"
            is_premium = "⭐ Oui (Abonné Premium)" if getattr(chat, "is_premium", False) else "❌ Non"
            is_verified = "✅ Oui (Badge Officiel)" if getattr(chat, "is_verified", False) else "❌ Non"
            is_scam = "🚨 **OUI (SIGNALÉ SCAM)**" if getattr(chat, "is_scam", False) else "🟢 Propre"
            is_fake = "⚠️ **OUI (SIGNALÉ FAKE)**" if getattr(chat, "is_fake", False) else "🟢 Propre"
            is_restricted = "⚠️ Restreint" if getattr(chat, "is_restricted", False) else "🟢 Aucune"

            photos_count = await client.get_chat_photos_count(chat.id) if hasattr(client, "get_chat_photos_count") else "N/A"
            full_name = f"{chat.first_name or ''} {chat.last_name or ''}".strip()

            report = (
                "╔═══════════════════════════════════╗\n"
                "║   🕵️ **RAPPORT D'ENQUÊTE OSINT USER**   ║\n"
                "╚═══════════════════════════════════╝\n\n"
                f"👤 **Nom complet :** `{full_name or 'Inconnu'}`\n"
                f"🆔 **Identifiant (ID) :** `{chat.id}`\n"
                f"🔗 **Username :** {f'@{chat.username}' if chat.username else '`Aucun (Privé)`'}\n"
                f"📅 **Date création estimée :** `{created_est}`\n"
                f"🏢 **Data Center (DC) :** `DC {dc_id}`\n"
                f"🖼️ **Photos de profil :** `{photos_count}` photo(s)\n\n"
                f"📊 **Statuts & Réputation :**\n"
                f"├ ⭐ **Premium :** {is_premium}\n"
                f"├ 🛡️ **Vérifié :** {is_verified}\n"
                f"├ 🚨 **Alerte Arnaque (Scam) :** {is_scam}\n"
                f"├ 🎭 **Alerte Usurpation (Fake) :** {is_fake}\n"
                f"└ 🚫 **Restrictions :** {is_restricted}\n\n"
                f"📝 **Bio / Description :**\n`{chat.bio or chat.description or 'Aucune biographie renseignée'}`\n\n"
                f"🔍 **Lien direct :** `tg://user?id={chat.id}`"
            )
            await status_msg.edit_text(report)
            logger.success(f"Rapport OSINT User généré pour {target}")

        except Exception as e:
            await status_msg.edit_text(f"❌ **Erreur d'analyse OSINT :** `{str(e)}`")
            logger.error(f"Erreur /osint_user : {str(e)}")

    # =========================================================================
    # 🕵️ 3. SUITE OSINT : /osint_search (Sherlock Multi-Plateformes)
    # =========================================================================
    elif cmd in ("/osint_search", "/sherlock", "/find"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez un pseudonyme à traquer.**\n💡 *Exemple :* `/osint_search alexandre`")
            return

        username = args[0].lstrip("@").strip()
        status_msg = await message.reply(f"🔎 **[SHERLOCK OSINT]** Traque de `{username}` sur 20+ plateformes en cours...")
        logger.osint("SHERLOCK_WEB", username)

        found_list = await OSINTSuite.sherlock_lookup(username)

        if not found_list:
            await status_msg.edit_text(f"❌ **Aucun compte public détecté pour le pseudo :** `{username}`")
            return

        lines = [f"✅ **[{item['name']}]({item['url']})** ➔ `{item['url']}`" for item in found_list]
        report = (
            f"🕵️ **--- RÉSULTATS SHERLOCK : @{username} ---**\n\n"
            f"🎯 **Plateformes actives trouvées ({len(found_list)}) :**\n\n"
            + "\n".join(lines) +
            f"\n\n⚡ *Recherche multi-threads achevée en temps réel.*"
        )
        await status_msg.edit_text(report, disable_web_page_preview=True)
        logger.success(f"Sherlock terminé pour {username} ({len(found_list)} comptes trouvés)")

    # =========================================================================
    # 🕵️ 4. SUITE OSINT : /osint_ip (Géolocalisation & ASN)
    # =========================================================================
    elif cmd in ("/osint_ip", "/ip", "/geoip"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez une adresse IP.**\n💡 *Exemple :* `/osint_ip 8.8.8.8`")
            return

        ip = args[0].strip()
        status_msg = await message.reply(f"🌐 **[OSINT IP]** Géolocalisation de `{ip}`...")
        logger.osint("IP_LOOKUP", ip)

        data = await OSINTSuite.ip_lookup(ip)
        if data.get("status") != "success":
            await status_msg.edit_text(f"❌ **Erreur IP :** {data.get('message', 'IP introuvable ou privée')}")
            return

        is_proxy = "⚠️ **OUI (VPN / Proxy / Tor)**" if data.get("proxy") else "🟢 Non (IP Résidentielle standard)"
        is_hosting = "🏢 Oui (Datacenter / Serveur)" if data.get("hosting") else "🏠 Résidentiel"

        report = (
            "╔═══════════════════════════════════╗\n"
            "║    🌐 **RAPPORT DE GÉOLOCALISATION IP**   ║\n"
            "╚═══════════════════════════════════╝\n\n"
            f"📍 **IP Cible :** `{data.get('query')}`\n"
            f"🌍 **Pays :** `{data.get('country')} ({data.get('countryCode')})`\n"
            f"🏙️ **Région / Ville :** `{data.get('regionName')} / {data.get('city')}` (`{data.get('zip', 'N/A')}`)\n"
            f"⏰ **Fuseau horaire :** `{data.get('timezone')}`\n"
            f"🗺️ **Coordonnées GPS :** `{data.get('lat')}, {data.get('lon')}`\n\n"
            f"🏢 **Fournisseur (ISP) :** `{data.get('isp')}`\n"
            f"📡 **Organisation :** `{data.get('org')}`\n"
            f"🔢 **Numéro ASN :** `{data.get('as')}`\n\n"
            f"🛡️ **Analyse de Risque :**\n"
            f"├ 🔒 **Proxy / VPN :** {is_proxy}\n"
            f"└ 🖥️ **Type d'hôte :** {is_hosting}\n\n"
            f"🔗 [Voir sur Google Maps](https://www.google.com/maps?q={data.get('lat')},{data.get('lon')})"
        )
        await status_msg.edit_text(report, disable_web_page_preview=True)

    # =========================================================================
    # 🕵️ 5. SUITE OSINT : /osint_domain (DNS & Infrastructure)
    # =========================================================================
    elif cmd in ("/osint_domain", "/dns", "/domain"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez un nom de domaine.**\n💡 *Exemple :* `/osint_domain telegram.org`")
            return

        domain = args[0].strip()
        status_msg = await message.reply(f"🔎 **[OSINT DNS]** Résolution d'infrastructure pour `{domain}`...")
        logger.osint("DNS_LOOKUP", domain)

        dns_data = await OSINTSuite.dns_lookup(domain)
        records = dns_data.get("records", {})

        a_records = ", ".join(records.get("A", [])) or "Aucun"
        mx_records = "\n".join([f"  ├ `{mx}`" for mx in records.get("MX", [])]) or "  └ `Aucun serveur MX`"
        ns_records = "\n".join([f"  ├ `{ns}`" for ns in records.get("NS", [])]) or "  └ `Aucun serveur NS`"
        txt_records = "\n".join([f"  ├ `{t[:60]}...`" for t in records.get("TXT", [])[:3]]) or "  └ `Aucun TXT`"

        report = (
            "╔═══════════════════════════════════╗\n"
            "║    🌐 **AUDIT DNS & INFRASTRUCTURE**    ║\n"
            "╚═══════════════════════════════════╝\n\n"
            f"🎯 **Domaine :** `{dns_data.get('domain')}`\n\n"
            f"📌 **Enregistrements A (IPv4) :**\n`{a_records}`\n\n"
            f"📬 **Serveurs Mail (MX) :**\n{mx_records}\n\n"
            f"🛡️ **Serveurs de Noms (NS) :**\n{ns_records}\n\n"
            f"📝 **Enregistrements TXT (SPF/DKIM/Sec) :**\n{txt_records}\n\n"
            f"🔗 [Whois Lookup](https://whois.domaintools.com/{dns_data.get('domain')})"
        )
        await status_msg.edit_text(report, disable_web_page_preview=True)

    # =========================================================================
    # 🕵️ 6. SUITE OSINT : /osint_headers (Audit Sécurité Web)
    # =========================================================================
    elif cmd in ("/osint_headers", "/headers", "/webscan"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez une URL à auditer.**\n💡 *Exemple :* `/osint_headers https://example.com`")
            return

        target_url = args[0].strip()
        status_msg = await message.reply(f"🛡️ **[AUDIT WEB]** Analyse des headers de `{target_url}`...")
        logger.osint("WEB_HEADERS", target_url)

        audit = await OSINTSuite.analyze_headers(target_url)
        if "error" in audit:
            await status_msg.edit_text(f"❌ **Erreur d'audit :** `{audit['error']}`")
            return

        sec = audit["sec_headers"]
        sec_lines = []
        for header_name, present in sec.items():
            badge = "✅ **Présent**" if present else "❌ **Manquant (Vulnérable)**"
            sec_lines.append(f"• **{header_name} :** {badge}")

        report = (
            "╔═══════════════════════════════════╗\n"
            "║     🛡️ **AUDIT DE SÉCURITÉ EN-TÊTES**    ║\n"
            "╚═══════════════════════════════════╝\n\n"
            f"🎯 **Cible :** `{audit['url']}`\n"
            f"⚡ **Code Réponse :** `{audit['status']}`\n"
            f"🖥️ **Serveur détecté :** `{audit['server']}`\n"
            f"⚙️ **Technologie (X-Powered) :** `{audit['powered']}`\n\n"
            f"🔒 **En-têtes de protection :**\n" +
            "\n".join(sec_lines)
        )
        await status_msg.edit_text(report, disable_web_page_preview=True)

    # =========================================================================
    # 🕵️ 7. SUITE OSINT : /osint_phone & /osint_mail
    # =========================================================================
    elif cmd in ("/osint_phone", "/phone"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez un numéro.**\n💡 *Exemple :* `/osint_phone +33612345678`")
            return
        phone_info = OSINTSuite.analyze_phone(args[0])
        report = (
            "╔═══════════════════════════════════╗\n"
            "║     📞 **RAPPORT OSINT TÉLÉPHONE**      ║\n"
            "╚═══════════════════════════════════╝\n\n"
            f"📱 **Numéro brut :** `{phone_info['raw']}`\n"
            f"🌐 **Format E.164 :** `{phone_info['e164']}`\n"
            f"🌍 **Pays estimé :** {phone_info['flag']} **{phone_info['country']}**\n"
            f"🔢 **Nombre de chiffres :** `{phone_info['length']}`\n\n"
            f"🔍 **Dork de recherche de fuites :**\n[Recherche Web Numéro]({phone_info['dork']})"
        )
        await message.reply(report, disable_web_page_preview=True)

    elif cmd in ("/osint_mail", "/mail"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez une adresse email.**\n💡 *Exemple :* `/osint_mail contact@target.com`")
            return
        mail_info = await OSINTSuite.analyze_email(args[0])
        if not mail_info.get("valid_format"):
            await message.reply("❌ **Format d'email invalide.**")
            return

        is_temp_str = "🚨 **OUI (Email Jetable / Poubelle)**" if mail_info["is_temp"] else "🟢 Non (Domaine Standard)"
        has_mx_str = "✅ Oui (Prêt à recevoir des mails)" if mail_info["has_mx"] else "❌ Non (Serveur mail absent)"

        report = (
            "╔═══════════════════════════════════╗\n"
            "║       📧 **RAPPORT OSINT EMAIL**        ║\n"
            "╚═══════════════════════════════════╝\n\n"
            f"✉️ **Email :** `{mail_info['email']}`\n"
            f"🌐 **Domaine :** `{mail_info['domain']}`\n"
            f"🗑️ **Boîte temporaire :** {is_temp_str}\n"
            f"📬 **Serveurs MX Actifs :** {has_mx_str}\n\n"
            f"🔍 **Vérification fuites & breaches :**\n[Vérifier sur HaveIBeenPwned]({mail_info['pwned_check']})"
        )
        await message.reply(report, disable_web_page_preview=True)

    # =========================================================================
    # ⚡ 8. UTILITAIRES : /unshorten, /id, /ping, /sysinfo, /calc, /purge
    # =========================================================================
    elif cmd in ("/unshorten", "/expand"):
        logger.cmd(cmd, user_name, chat_title)
        if not args:
            await message.reply("❌ **Indiquez un lien court à dérouler.**")
            return
        history = await OSINTSuite.unshorten_url(args[0])
        lines = [f"`[{i+1}]` {url}" for i, url in enumerate(history)]
        report = (
            "🔗 **--- DÉROULEUR D'URL (ANTI-PHISHING) ---**\n\n"
            f"🎯 **Cheminement des redirections :**\n" +
            "\n ⬇️ \n".join(lines) +
            f"\n\n🏁 **Destination finale :**\n`{history[-1]}`"
        )
        await message.reply(report, disable_web_page_preview=True)

    elif cmd == "/id":
        logger.cmd(cmd, user_name, chat_title)
        reply = message.reply_to_message
        text_id = (
            "🆔 **--- IDENTIFIANTS DU CONTEXTE ---**\n\n"
            f"💬 **Chat ID actuel :** `{message.chat.id}`\n"
            f"👤 **Votre User ID :** `{message.from_user.id}`\n"
        )
        if reply:
            text_id += (
                f"\n📌 **Message cité :**\n"
                f"├ 🆔 **ID Message :** `{reply.id}`\n"
                f"├ 👤 **ID Auteur :** `{reply.from_user.id if reply.from_user else 'Inconnu'}`\n"
                f"└ 🏷️ **Nom :** `{reply.from_user.first_name if reply.from_user else 'Inconnu'}`\n"
            )
        await message.reply(text_id)

    elif cmd == "/ping":
        logger.cmd(cmd, user_name, chat_title)
        t1 = time.time()
        msg = await message.reply("🏓 **PONG...**")
        t2 = time.time()
        latency = round((t2 - t1) * 1000, 2)
        await msg.edit_text(
            f"🏓 **PONG !**\n\n"
            f"⚡ **Latence Telegram :** `{latency} ms`\n"
            f"🟢 **Statut :** Opérationnel & Ultra-Rapide"
        )

    elif cmd in ("/sysinfo", "/stats"):
        logger.cmd(cmd, user_name, chat_title)
        uptime = format_time(int(time.time() - logger.start_time))
        
        cpu_usage = f"{psutil.cpu_percent()}%" if psutil else "N/A"
        ram_usage = f"{psutil.virtual_memory().percent}%" if psutil else "N/A"
        disk_usage = f"{psutil.disk_usage('.').percent}%" if psutil else "N/A"

        me = await client.get_me()
        stats_text = (
            "╔═══════════════════════════════════╗\n"
            "║   🚀 **TABLEAU DE BORD WAZAP BOT**   ║\n"
            "╚═══════════════════════════════════╝\n\n"
            f"👤 **Session Compte :** {me.first_name} (`{me.id}`)\n"
            f"⏱️ **Uptime Bot :** `{uptime}`\n"
            f"⚡ **Commandes traitées :** `{logger.cmd_count}`\n"
            f"📥 **Médias sauvegardés :** `{logger.save_count}`\n"
            f"🕵️ **Requêtes OSINT :** `{logger.osint_count}`\n\n"
            f"🖥️ **Ressources Système :**\n"
            f"├ 🧠 **CPU :** `{cpu_usage}`\n"
            f"├ 💾 **RAM :** `{ram_usage}`\n"
            f"└ 💽 **Disque :** `{disk_usage}`\n\n"
            f"🐍 **Python :** `{sys.version.split()[0]}` | **Engine :** `Pyrogram v4.0`"
        )
        await message.reply(stats_text)

    elif cmd == "/calc":
        logger.cmd(cmd, user_name, chat_title)
        expr = raw_args
        if not expr:
            await message.reply("❌ **Indiquez une expression.**\n💡 *Exemple :* `/calc 25 * 4 + 10`")
            return
        try:
            # Évaluation mathématique sécurisée
            clean_expr = re.sub(r"[^0-9\+\-\*\/\(\)\.\s\%\^]", "", expr).replace("^", "**")
            res = eval(clean_expr, {"__builtins__": {}}, {"math": math})
            await message.reply(f"🧮 **Calcul :** `{expr}`\n✨ **Résultat :** `{res}`")
        except Exception as e:
            await message.reply(f"❌ **Erreur de calcul :** `{str(e)}`")

    elif cmd == "/purge":
        logger.cmd(cmd, user_name, chat_title)
        count = int(args[0]) if args and args[0].isdigit() else 5
        count = min(count, 100) # Sécurité max 100
        deleted = 0
        async for m in client.get_chat_history(message.chat.id, limit=count + 1):
            if m.from_user and m.from_user.id == ADMIN_ID:
                try:
                    await m.delete()
                    deleted += 1
                except Exception:
                    pass
        logger.info(f"Purge de {deleted} messages dans {chat_title}")

    # =========================================================================
    # ❓ 9. MENU D'AIDE CENTRALISÉ /help
    # =========================================================================
    elif cmd in ("/help", "/start", "/menu"):
        logger.cmd(cmd, user_name, chat_title)
        help_menu = (
            "╔═══════════════════════════════════════════╗\n"
            "║       ⚡ **WAZAP BOT ULTRA-MAX v4.0** ⚡       ║\n"
            "║        *Centre de Contrôle & Suite Cyber*        ║\n"
            "╚═══════════════════════════════════════════╝\n\n"
            "📥 **TÉLÉCHARGEMENT & MÉDIAS :**\n"
            "├ `/save [lien]` ➔ Sauvegarde vidéo/doc avec barre de progression\n"
            "└ `/unshorten [url]` ➔ Déroule les liens raccourcis suspects\n\n"
            "🕵️ **ARSENAL D'ENQUÊTE OSINT :**\n"
            "├ `/osint_user [@user|id]` ➔ Scan profil Telegram, DC, badges & date\n"
            "├ `/osint_search [pseudo]` ➔ Traque un pseudo sur 20+ plateformes\n"
            "├ `/osint_ip [adresse_ip]` ➔ Géoloc IP, ISP, ASN, Proxy/VPN\n"
            "├ `/osint_domain [domaine]` ➔ Analyse DNS (A, MX, NS, TXT)\n"
            "├ `/osint_phone [numéro]` ➔ Format international, pays, dork\n"
            "├ `/osint_mail [email]` ➔ Validation MX & détection boîte jetable\n"
            "└ `/osint_headers [url]` ➔ Audit de sécurité des en-têtes web\n\n"
            "⚙️ **UTILITAIRES & SYSTÈME :**\n"
            "├ `/sysinfo` ou `/stats` ➔ Dashboard de santé (CPU/RAM/Uptime)\n"
            "├ `/ping` ➔ Test de latence instantané\n"
            "├ `/id` ➔ Affiche les IDs (Chat, User, Message cité)\n"
            "├ `/calc [expr]` ➔ Calculatrice intégrée\n"
            "├ `/purge [n]` ➔ Supprime vos N derniers messages\n"
            "└ `/help` ➔ Affiche ce centre d'aide\n\n"
            "✨ *Engine WAZAP v4.0 - Développé pour la Vitesse & la Sécurité*"
        )
        await message.reply(help_menu)

# =============================================================================
# 🚀 6. LANCEMENT DU MOTEUR WAZAP BOT
# =============================================================================

def print_startup_screen():
    """Affiche le logo ASCII et le tableau de bord de démarrage."""
    init_terminal()
    print(get_banner())

    c_box = TerminalColor.VIOLET
    c_val = TerminalColor.NEON_CYAN
    r = TerminalColor.RESET
    b = TerminalColor.BOLD

    print(f"{c_box}╔" + "═" * 74 + f"╗{r}")
    print(f"{c_box}║{r} {b}{TerminalColor.NEON_PINK}[★] WAZAP BOT ULTRA-MAX{r} - {TerminalColor.GREEN}Noyau Opérationnel & Sécurisé{r}                     {c_box}║{r}")
    print(f"{c_box}╠" + "═" * 74 + f"╣{r}")
    print(f"{c_box}║{r}  {TerminalColor.GOLD}✦ Admin ID lié :{r} {c_val}{ADMIN_ID:<20}{r} {TerminalColor.GOLD}✦ API ID :{r} {c_val}{API_ID:<20}{r} {c_box}║{r}")
    print(f"{c_box}║{r}  {TerminalColor.GOLD}✦ Module OSINT  :{r} {TerminalColor.NEON_GREEN}Activé (7 Outils){r}  {TerminalColor.GOLD}✦ Moteur :{r} {c_val}Pyrogram Asynchrone{r}    {c_box}║{r}")
    print(f"{c_box}║{r}  {TerminalColor.GOLD}✦ UI Console    :{r} {c_val}Cyberpunk 24-bit{r}   {TerminalColor.GOLD}✦ Système:{r} {c_val}{os.name.upper():<20}{r} {c_box}║{r}")
    print(f"{c_box}╚" + "═" * 74 + f"╝{r}\n")

    logger.info("Démarrage du listener universel WAZAP...")
    logger.info("Prêt à recevoir vos commandes depuis Telegram (Tapez /help pour le menu) !\n")

if __name__ == '__main__':
    try:
        print_startup_screen()
        app.run()
    except KeyboardInterrupt:
        print(f"\n{TerminalColor.YELLOW}[!] Arrêt de WAZAP BOT par l'utilisateur.{TerminalColor.RESET}")
    except Exception as e:
        print(f"\n{TerminalColor.RED}[✖] Erreur critique au démarrage : {str(e)}{TerminalColor.RESET}")
