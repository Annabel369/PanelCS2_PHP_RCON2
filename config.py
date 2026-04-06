# config.py
import json
import os

# Caminho para o arquivo de configurações dinâmicas
SETTINGS_FILE = os.path.join(os.path.dirname(__file__), 'settings.json')

def load_settings():
    defaults = {
        "steam_token": "020094507D2372836C9840E106FD8E2C",
        "start_map": "de_anubis",
        "server_name": "CS2 Server"
    }
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, 'r') as f:
                return {**defaults, **json.load(f)}
        except:
            pass
    return defaults

settings = load_settings()

# Configurações do RCON
RCON_HOST = '26.43.61.19'
RCON_PORT = 27018
RCON_PASSWORD = 'GZPWA3PyZ7zonPf'

# Diretório do servidor CS2
CS2_SERVER_DIR = r'C:\cs2-ds\game\bin\win64'

def get_cs2_start_command():
    current_settings = load_settings()
    token = current_settings.get("steam_token", "")
    start_map = current_settings.get("start_map", "de_anubis")
    server_name = current_settings.get("server_name", "CS2 Server")
    
    cmd = [
        'cs2.exe',
        '-dedicated',
        '-condebug',
        '-usercon',
        '-insecure',
        '-ip', RCON_HOST,
        '-port', str(RCON_PORT),
        '+rcon_port', str(RCON_PORT),
        '+rcon_password', RCON_PASSWORD,
        '+map', start_map,
        '-maxplayers', '32',
        '+hostname', server_name,
        '+game_type', '0',
        '+game_mode', '0'
    ]
    
    if token:
        cmd.extend(['+sv_setsteamaccount', token])
        
    return cmd


# Caminho do SteamCMD e diretório de instalação
STEAMCMD_PATH = r'C:\steamcmd\steamcmd.exe'
STEAMCMD_INSTALL_DIR = r'C:\cs2-ds'
STEAM_APP_ID = '730'

# Novos Caminhos para Monitoramento e Logs
STEAM_INF_PATH = r'C:\cs2-ds\game\csgo\steam.inf'
STEAM_MANIFEST_PATH = r'C:\cs2-ds\steamapps\appmanifest_730.acf'
STEAMCMD_CONSOLE_LOG = r'C:\steamcmd\logs\console_log.txt'
OFFLINE_LOG_PATH = r'C:\Apache24\htdocs\Counter-Strike_agent\off_log.txt'

# Porta do agente Flask
AGENT_PORT = 5000