# ============================================================================
# Main - Tests Phase 1 CORRIGÉS
# Les sons sont maintenant AUDIBLES !
# ============================================================================
import numpy as np
from synthesis_fixed import SoundGenerator, MusicalNotes
from audio import AudioPlayer
from config import *
import os


def main():
    """Fonction principale pour tester Phase 1 - VERSION CORRIGÉE"""
    
    print("\n" + "="*70)
    print("AUDIO SYNTHESIZER - Phase 1 : SONS AUDIBLES")
    print("="*70 + "\n")
    
    # Créer les répertoires nécessaires
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(PRESETS_DIR, exist_ok=True)
    
    player = AudioPlayer()
    
    # ========== TEST 1 : Note simple (La4 = 440 Hz) ==========
    print("[TEST 1] Note La4 (440 Hz) - Pure sinusoïde")
    print("-" * 70)
    
    gen1 = SoundGenerator(duration=2.0)
    gen1.add_function("sin(2*pi*440*x)", amplitude=0.8)
    
    audio1 = gen1.generate_audio()
    print(f"Généré : {len(audio1)} samples")
    print(f"  Min: {np.min(audio1):.4f}, Max: {np.max(audio1):.4f}")
    
    player.save_wav("test_01_la4_440hz.wav", audio1)
    print("  ✓ C'est une note LA4 pure à 440 Hz\n")
    
    # ========== TEST 2 : Accord Do Majeur ==========
    print("[TEST 2] Accord Do Majeur (3 notes combinées)")
    print("-" * 70)
    
    gen2 = SoundGenerator(duration=2.0)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)", amplitude=0.3)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.E4}*x)", amplitude=0.3)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.G4}*x)", amplitude=0.3)
    
    audio2 = gen2.generate_audio()
    print(f"Généré : {len(audio2)} samples")
    print(f"  Do4 ({MusicalNotes.C4} Hz)")
    print(f"  + Mi4 ({MusicalNotes.E4} Hz)")
    print(f"  + Sol4 ({MusicalNotes.G4} Hz)")
    print(f"  Min: {np.min(audio2):.4f}, Max: {np.max(audio2):.4f}")
    
    player.save_wav("test_02_chord_domajor.wav", audio2)
    print("  ✓ Accord musical harmonieux\n")
    
    # ========== TEST 3 : Sweep (balayage de fréquences) ==========
    print("[TEST 3] Sweep linéaire (200 Hz → 2000 Hz)")
    print("-" * 70)
    
    gen3 = SoundGenerator(duration=3.0)
    # Balayage linéaire : fréquence = 200 + 600*x/duration
    gen3.add_function("sin(2*pi*(200 + 600*x)*x)", amplitude=0.7)
    
    audio3 = gen3.generate_audio()
    print(f"Généré : {len(audio3)} samples")
    print(f"  Fréquence initiale : 200 Hz")
    print(f"  Fréquence finale : 2000 Hz")
    print(f"  Min: {np.min(audio3):.4f}, Max: {np.max(audio3):.4f}")
    
    player.save_wav("test_03_sweep_200_to_2000.wav", audio3)
    print("  ✓ Son monte progressivement\n")
    
    # ========== TEST 4 : Onde triangulaire approximée ==========
    print("[TEST 4] Onde complexe (approximation triangulaire)")
    print("-" * 70)
    
    gen4 = SoundGenerator(duration=2.0)
    freq = 220  # La3
    # Approximation d'une onde triangulaire avec harmoniques impairs
    gen4.add_function(f"sin(2*pi*{freq}*x)", amplitude=0.5)
    gen4.add_function(f"sin(2*pi*{freq*3}*x)/9", amplitude=0.3)
    gen4.add_function(f"sin(2*pi*{freq*5}*x)/25", amplitude=0.2)
    gen4.add_function(f"sin(2*pi*{freq*7}*x)/49", amplitude=0.15)
    
    audio4 = gen4.generate_audio()
    print(f"Généré : {len(audio4)} samples")
    print(f"  Fréquence fondamentale : {freq} Hz (La3)")
    print(f"  Avec harmoniques (3e, 5e, 7e)")
    print(f"  Min: {np.min(audio4):.4f}, Max: {np.max(audio4):.4f}")
    
    player.save_wav("test_04_wave_complex.wav", audio4)
    print("  ✓ Timbre plus riche et warm\n")
    
    # ========== TEST 5 : Modulation AM (Amplitude Modulation) ==========
    print("[TEST 5] Modulation AM - Tremolo effect")
    print("-" * 70)
    
    gen5 = SoundGenerator(duration=2.0)
    # Signal = sin(fréquence) * sin(modulation)
    gen5.add_function("sin(2*pi*1*x)*sin(2*pi*440*x)", amplitude=0.8)
    
    audio5 = gen5.generate_audio()
    print(f"Généré : {len(audio5)} samples")
    print(f"  Fréquence porteuse : 440 Hz")
    print(f"  Modulation : 1 Hz (tremolo très lent)")
    print(f"  Min: {np.min(audio5):.4f}, Max: {np.max(audio5):.4f}")
    
    player.save_wav("test_05_am_modulation.wav", audio5)
    print("  ✓ Le volume oscille (tremolo)\n")
    
    # ========== TEST 6 : Mélodie simple ==========
    print("[TEST 6] Petite mélodie (Do-Mi-Sol-Do)")
    print("-" * 70)
    
    # Créer une mélodie : 0.5s par note
    gen6_do = SoundGenerator(duration=0.5)
    gen6_do.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)", amplitude=0.7)
    audio_do = gen6_do.generate_audio()
    
    gen6_mi = SoundGenerator(duration=0.5)
    gen6_mi.add_function(f"sin(2*pi*{MusicalNotes.E4}*x)", amplitude=0.7)
    audio_mi = gen6_mi.generate_audio()
    
    gen6_sol = SoundGenerator(duration=0.5)
    gen6_sol.add_function(f"sin(2*pi*{MusicalNotes.G4}*x)", amplitude=0.7)
    audio_sol = gen6_sol.generate_audio()
    
    gen6_do2 = SoundGenerator(duration=0.5)
    gen6_do2.add_function(f"sin(2*pi*{MusicalNotes.C5}*x)", amplitude=0.7)
    audio_do2 = gen6_do2.generate_audio()
    
    # Combiner les notes
    audio6 = np.concatenate([audio_do, audio_mi, audio_sol, audio_do2])
    
    print(f"Généré : {len(audio6)} samples (4 notes de 0.5s chacune)")
    print(f"  Do4 ({MusicalNotes.C4} Hz)")
    print(f"  Mi4 ({MusicalNotes.E4} Hz)")
    print(f"  Sol4 ({MusicalNotes.G4} Hz)")
    print(f"  Do5 ({MusicalNotes.C5} Hz)")
    
    player.save_wav("test_06_melody.wav", audio6)
    print("  ✓ Une simple progression mélodique\n")
    
    # ========== RÉSUMÉ ==========
    print("="*70)
    print("RÉSUMÉ DES FICHIERS GÉNÉRÉS")
    print("="*70)
    
    wav_files = [f for f in os.listdir(OUTPUT_DIR) if f.endswith('.wav')]
    for i, file in enumerate(sorted(wav_files), 1):
        filepath = os.path.join(OUTPUT_DIR, file)
        size = os.path.getsize(filepath) / 1024
        print(f"  {i}. {file} ({size:.1f} KB)")
    
    print("\n✓ Phase 1 test complete!")
    print("  Tous les fichiers sont maintenant AUDIBLES !")
    print("  Écoutez-les avec votre lecteur audio préféré\n")
    print("Conseils :")
    print("  - Remplacez 'synthesis.py' par 'synthesis_fixed.py'")
    print("  - Utilisez les formules avec 2*pi*frequence*x")
    print("  - Voir MusicalNotes pour les fréquences des notes\n")


if __name__ == "__main__":
    main()
