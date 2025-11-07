# ============================================================================
# Audio Synthesizer - Configuration File
# ============================================================================
# Ce fichier contient toutes les constantes globales de l'application
# Modifiez ces valeurs pour adapter le comportement par défaut
# ============================================================================

# -------- AUDIO PARAMETERS --------
SAMPLE_RATE = 44100           # Fréquence d'échantillonnage (Hz) - 44.1 kHz
SAMPLE_WIDTH = 2              # Profondeur en bits / 8 - 16-bit = 2 bytes
CHANNELS = 1                  # 1 = Mono, 2 = Stéréo
BIT_DEPTH = 16                # 16-bit PCM

# -------- DEFAULT PARAMETERS --------
DEFAULT_DURATION = 5.0        # Durée par défaut en secondes
DEFAULT_NUM_FUNCTIONS = 10    # Nombre max de fonctions par défaut
DEFAULT_EQ_BANDS = 10         # Nombre de bandes EQ

# -------- AUDIO LIMITS --------
MIN_AMPLITUDE = -32768        # Min pour int16
MAX_AMPLITUDE = 32767         # Max pour int16
NORMALIZED_MIN = -1.0         # Min pour float normalisé
NORMALIZED_MAX = 1.0          # Max pour float normalisé

# -------- DIRECTORIES --------
PRESETS_DIR = "presets"       # Dossier pour les presets
OUTPUT_DIR = "output"         # Dossier pour les fichiers WAV générés
LOGS_DIR = "logs"             # Dossier pour les logs

# -------- FUTURE UPGRADES (Structure extensible) --------
SUPPORTED_FORMATS = ["WAV"]   # Formats supportés - peut ajouter MP3, FLAC, OGG
SUPPORTED_CHANNELS = [1, 2]   # Mono et Stéréo pour futur
SUPPORTED_BIT_DEPTHS = [16]   # 16-bit pour maintenant, 24/32 pour futur
SUPPORTED_SAMPLE_RATES = [44100, 48000, 96000]  # 44.1k pour maintenant

# -------- SYNTHESIS PARAMETERS --------
FFT_SIZE = 2048               # Taille de la FFT pour l'EQ
HOP_LENGTH = 512              # Hop length pour le traitement temps réel
WINDOW_TYPE = "hann"          # Type de fenêtre pour FFT

# -------- GUI PARAMETERS --------
WINDOW_WIDTH = 1200           # Largeur de la fenêtre GUI (pixels)
WINDOW_HEIGHT = 800           # Hauteur de la fenêtre GUI (pixels)
PLOT_SAMPLES = 2000           # Nombre d'échantillons à afficher dans la courbe