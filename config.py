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

# Comando para iniciar o servidor CS2
CS2_START_COMMAND = [
    'cs2.exe',
    '-dedicated',
    '-condebug',                       # gera arquivo de log do console
    '-usercon',                        # habilita RCON
    '-ip', RCON_HOST,                  # IP do servidor
    '-port', str(RCON_PORT),           # porta do servidor
    '+rcon_port', str(RCON_PORT),      # porta RCON
    '+rcon_password', RCON_PASSWORD,   # senha RCON
    '+map', settings['start_map'],
    '-maxplayers', '32',
    '+sv_setsteamaccount', settings['steam_token'],
    '+hostname', settings['server_name'],
    '+servercfgfile', 'server.cfg',
    '+game_type', '0',
    '+game_mode', '0'
]


# Caminho do SteamCMD e diretório de instalação
STEAMCMD_PATH = r'C:\steamcmd\steamcmd.exe'
STEAMCMD_INSTALL_DIR = r'C:\cs2-ds'
STEAM_APP_ID = '730'

# Porta do agente Flask
AGENT_PORT = 5000