# ============================================================================
# Main - Point d'entrée pour tester la Phase 1
# ============================================================================
import numpy as np
from synthesis import SoundGenerator
from audio import AudioPlayer
from config import *
import os


def main():
    """Fonction principale pour tester Phase 1"""
    
    print("\n" + "="*70)
    print("AUDIO SYNTHESIZER - Phase 1 : Structure de base")
    print("="*70 + "\n")
    
    # Créer les répertoires nécessaires
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(PRESETS_DIR, exist_ok=True)
    
    # ========== TEST 1 : Génération simple ==========
    print("[TEST 1] Génération d'une sinusoïde simple")
    print("-" * 70)
    
    generator = SoundGenerator(duration=3.0)
    generator.add_function("sin(x)", amplitude=0.8)
    
    audio = generator.generate_audio()
    info = generator.get_signal_info()
    
    print(f"\nSignal généré :")
    print(f"  Durée: {info['duration']}s")
    print(f"  Samples: {info['num_samples']}")
    print(f"  Min: {np.min(audio):.4f}, Max: {np.max(audio):.4f}")
    
    # Sauvegarder
    player = AudioPlayer()
    player.save_wav("test_01_sine.wav", audio)
    
    # ========== TEST 2 : Combinaison de fonctions ==========
    print("\n[TEST 2] Combinaison de plusieurs fonctions")
    print("-" * 70)
    
    generator2 = SoundGenerator(duration=3.0)
    generator2.add_function("sin(2*x)", amplitude=0.6)
    generator2.add_function("0.5*cos(4*x)", amplitude=0.4)
    generator2.add_function("0.3*sin(6*x)", amplitude=0.3)
    
    audio2 = generator2.generate_audio()
    info2 = generator2.get_signal_info()
    
    print(f"\nSignal combiné :")
    for i, func in enumerate(info2['functions'], 1):
        print(f"  {i}. {func}")
    print(f"  Min: {np.min(audio2):.4f}, Max: {np.max(audio2):.4f}")
    
    player.save_wav("test_02_combined.wav", audio2)
    
    # ========== TEST 3 : Domaine temporel personnalisé ==========
    print("\n[TEST 3] Domaine temporel personnalisé [0, 4π]")
    print("-" * 70)
    
    generator3 = SoundGenerator(duration=2.0)
    generator3.set_time_domain(0, 4*np.pi)
    generator3.add_function("sin(x)", amplitude=0.7)
    generator3.add_function("0.5*cos(0.5*x)", amplitude=0.5)
    
    audio3 = generator3.generate_audio()
    print(f"\nSignal avec domaine [0, 4π] :")
    print(f"  Min: {np.min(audio3):.4f}, Max: {np.max(audio3):.4f}")
    
    player.save_wav("test_03_custom_domain.wav", audio3)
    
    # ========== TEST 4 : Prévisualisation de courbe ==========
    print("\n[TEST 4] Prévisualisation de courbe")
    print("-" * 70)
    
    x_prev, y_prev = generator3.get_waveform_preview(num_points=100)
    print(f"\nCourbe de prévisualisation (100 points) :")
    print(f"  x range: [{x_prev[0]:.2f}, {x_prev[-1]:.2f}]")
    print(f"  y range: [{np.min(y_prev):.3f}, {np.max(y_prev):.3f}]")
    print(f"  Premiers y values: {y_prev[:5]}")
    
    # ========== TEST 5 : Amplitude normalisée ==========
    print("\n[TEST 5] Normalisation automatique (signal fort)")
    print("-" * 70)
    
    generator4 = SoundGenerator(duration=2.0)
    generator4.add_function("2*sin(x)", amplitude=1.0)  # Amplitude forte
    generator4.add_function("1.5*cos(2*x)", amplitude=0.8)
    
    audio4 = generator4.generate_audio()
    print(f"\nSignal avec amplitude forte (normalisé) :")
    print(f"  Min: {np.min(audio4):.4f}, Max: {np.max(audio4):.4f}")
    
    player.save_wav("test_04_normalized.wav", audio4)
    
    # ========== RÉSUMÉ ==========
    print("\n" + "="*70)
    print("RÉSUMÉ DES FICHIERS GÉNÉRÉS")
    print("="*70)
    
    wav_files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith('.wav')]
    for i, file in enumerate(sorted(wav_files), 1):
        filepath = os.path.join(OUTPUT_DIR, file)
        size = os.path.getsize(filepath) / 1024  # En KB
        print(f"  {i}. {file} ({size:.1f} KB)")
    
    print("\n✓ Phase 1 test complete!")
    print("  Écoutez les fichiers WAV générés dans le dossier 'output'")
    print("  Les fichiers sont au format 44.1 kHz, 16-bit, Mono\n")


if __name__ == "__main__":
    main()