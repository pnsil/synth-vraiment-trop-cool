# TEMPLATE - Créez votre premier son !
# Copie ce fichier en tant que "mon_son.py" et modifiez-le

import numpy as np
from synthesis import SoundGenerator
from audio import AudioPlayer

# ========== CONFIGURATION ==========
DURATION = 3.0                          # Durée en secondes
TIME_DOMAIN = [0, 2*np.pi]             # Intervalle de répétition

# ========== CRÉER LE GÉNÉRATEUR ==========
gen = SoundGenerator(duration=DURATION)
gen.set_time_domain(TIME_DOMAIN[0], TIME_DOMAIN[1])

# ========== AJOUTER VOS FONCTIONS ==========
# Exemple 1 : Sinusoïde simple
gen.add_function("sin(x)", amplitude=0.8)

# Exemple 2 : Ajouter une deuxième fonction
# gen.add_function("0.5*cos(2*x)", amplitude=0.5)

# Exemple 3 : Et une troisième
# gen.add_function("0.3*sin(4*x)", amplitude=0.3)

# ========== GÉNÉRER L'AUDIO ==========
print("Génération en cours...")
audio = gen.generate_audio()

# ========== AFFICHER LES INFOS ==========
info = gen.get_signal_info()
print(f"\nSignal généré :")
print(f"  Durée : {info['duration']}s")
print(f"  Samples : {info['num_samples']}")
print(f"  Min/Max : {np.min(audio):.3f} / {np.max(audio):.3f}")
print(f"  Fonctions : {len(info['functions'])}")

# ========== SAUVEGARDER ==========
player = AudioPlayer()
filename = player.save_wav("mon_son.wav", audio)

print(f"\n✓ Fichier sauvegardé : {filename}")
print("  Ouvrez-le avec votre lecteur audio préféré !")

# ========== BONUS : VISUALISER LA COURBE ==========
# Décommenter si matplotlib est installé
# import matplotlib.pyplot as plt
# x, y = gen.get_waveform_preview(500)
# plt.figure(figsize=(10, 4))
# plt.plot(x, y, linewidth=2)
# plt.xlabel("Temps normalisé (x)")
# plt.ylabel("Amplitude")
# plt.title("Forme d'onde générée")
# plt.grid(True, alpha=0.3)
# plt.show()