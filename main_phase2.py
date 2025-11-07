# ============================================================================
# Main Phase 2 - Tests avec ExpressionParser
# ============================================================================
import numpy as np
from synthesis_phase2 import SoundGenerator, MusicalNotes
from audio import AudioPlayer
from config import *
import os


def main():
    """Tests de la Phase 2 avec parser SymPy"""
    
    print("\n" + "="*70)
    print("AUDIO SYNTHESIZER - Phase 2 : Parser SymPy + Meilleure gestion erreurs")
    print("="*70 + "\n")
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    player = AudioPlayer()
    
    # ========== TEST 1 : Expressions valides simples ==========
    print("[TEST 1] Expressions valides simples")
    print("-" * 70)
    
    test_expressions = [
        "sin(2*pi*440*x)",
        "cos(2*pi*220*x)",
        "sqrt(x)*sin(100*x)",
        "exp(-x/2)*sin(10*x)",
    ]
    
    for expr in test_expressions:
        gen = SoundGenerator(duration=1.0)
        try:
            gen.add_function(expr, amplitude=0.3)
            print(f"  ✓ {expr}")
        except ValueError as e:
            print(f"  ✗ {expr} : {e}")
    
    # ========== TEST 2 : Détection d'erreurs ==========
    print("\n[TEST 2] Détection d'erreurs dans les expressions")
    print("-" * 70)
    
    invalid_expressions = [
        "sin(undefined_func(x))",
        "cos(x",  # Parenthèse manquante
        "sin(x) ++",  # Syntaxe invalide
        "tan(x^2)",  # ^ au lieu de **
    ]
    
    for expr in invalid_expressions:
        gen = SoundGenerator(duration=1.0)
        try:
            gen.add_function(expr, amplitude=0.5)
            print(f"  ✗ {expr} - N'aurait pas dû passer!")
        except ValueError as e:
            print(f"  ✓ {expr}")
            print(f"    Erreur capturée : {str(e)[:60]}...")
    
    # ========== TEST 3 : Génération de sons ==========
    print("\n[TEST 3] Génération de sons")
    print("-" * 70)
    
    # Son 1 : La4 pur
    gen1 = SoundGenerator(duration=2.0)
    gen1.add_function("sin(2*pi*440*x)", amplitude=0.8)
    audio1 = gen1.generate_audio()
    player.save_wav("phase2_test_01_la4.wav", audio1)
    print("✓ test_01_la4.wav - Note pure")
    
    # Son 2 : Accord avec meilleur parsing
    gen2 = SoundGenerator(duration=2.0)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)", amplitude=0.25)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.E4}*x)", amplitude=0.25)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.G4}*x)", amplitude=0.25)
    audio2 = gen2.generate_audio()
    player.save_wav("phase2_test_02_chord.wav", audio2)
    print("✓ test_02_chord.wav - Accord Do Majeur")
    
    # Son 3 : Oscillateur avec envelope
    gen3 = SoundGenerator(duration=3.0)
    gen3.add_function("exp(-x/3)*sin(2*pi*440*x)", amplitude=0.7)
    audio3 = gen3.generate_audio()
    player.save_wav("phase2_test_03_envelope.wav", audio3)
    print("✓ test_03_envelope.wav - Son avec decay")
    
    # Son 4 : Onde harmonique riche
    gen4 = SoundGenerator(duration=2.0)
    freq = 220
    gen4.add_function(f"sin(2*pi*{freq}*x)", amplitude=0.4)
    gen4.add_function(f"sin(2*pi*{freq*2}*x)/2", amplitude=0.2)
    gen4.add_function(f"sin(2*pi*{freq*3}*x)/3", amplitude=0.15)
    gen4.add_function(f"sin(2*pi*{freq*4}*x)/4", amplitude=0.1)
    audio4 = gen4.generate_audio()
    player.save_wav("phase2_test_04_harmonics.wav", audio4)
    print("✓ test_04_harmonics.wav - Onde harmonique")
    
    # Son 5 : Sweep avec SymPy
    gen5 = SoundGenerator(duration=3.0)
    gen5.add_function("sin(2*pi*(100 + 200*x/3)*x)", amplitude=0.7)
    audio5 = gen5.generate_audio()
    player.save_wav("phase2_test_05_sweep.wav", audio5)
    print("✓ test_05_sweep.wav - Balayage linéaire")
    
    # ========== TEST 4 : Gestion des erreurs ==========
    print("\n[TEST 4] Gestion robuste des erreurs")
    print("-" * 70)
    
    gen = SoundGenerator(duration=1.0)
    gen.add_function("sin(2*pi*440*x)", amplitude=0.5)
    
    # Ajouter une fonction valide
    print("  ✓ Fonction 1 ajoutée")
    
    # Essayer d'ajouter une fonction invalide
    try:
        gen.add_function("sin(bad_func(x))", amplitude=0.3)
        print("  ✗ Fonction 2 invalide n'a pas été rejetée")
    except ValueError:
        print("  ✓ Fonction 2 invalide rejetée correctement")
    
    # Le signal doit toujours être générable avec la fonction 1
    audio = gen.generate_audio()
    print(f"  ✓ Signal généré avec {gen.get_signal_info()['num_functions']} fonction(s)")
    
    # ========== TEST 5 : Informations disponibles ==========
    print("\n[TEST 5] Informations sur les symboles disponibles")
    print("-" * 70)
    
    gen = SoundGenerator()
    print(f"  Fonctions : {', '.join(gen.get_available_functions())}")
    print(f"  Constantes : {', '.join(gen.get_available_constants())}")
    
    # ========== TEST 6 : Cache et performance ==========
    print("\n[TEST 6] Performance et cache")
    print("-" * 70)
    
    import time
    
    gen = SoundGenerator(duration=5.0)
    expr = "exp(-x/5)*sin(2*pi*440*x) + 0.3*sin(2*pi*880*x)"
    
    # Première fois (parsing)
    start = time.time()
    gen.add_function(expr, amplitude=0.7)
    audio = gen.generate_audio()
    time1 = time.time() - start
    
    # Deuxième fois (cache)
    gen.clear_functions()
    start = time.time()
    gen.add_function(expr, amplitude=0.7)
    audio = gen.generate_audio()
    time2 = time.time() - start
    
    print(f"  Première génération : {time1*1000:.2f}ms (parsing)")
    print(f"  Deuxième génération : {time2*1000:.2f}ms (cache)")
    print(f"  Speedup : {time1/time2:.1f}x")
    
    # ========== RÉSUMÉ ==========
    print("\n" + "="*70)
    print("RÉSUMÉ - Phase 2")
    print("="*70)
    
    print("\n✅ Améliorations Phase 2 :")
    print("  ✓ Parser SymPy remplace eval() (plus sûr)")
    print("  ✓ Meilleure gestion des erreurs")
    print("  ✓ Cache des expressions compilées")
    print("  ✓ Support de plus de fonctions mathématiques")
    print("  ✓ Validation des expressions avant compilation")
    
    wav_files = [f for f in os.listdir(OUTPUT_DIR) if f.startswith('phase2')]
    print(f"\n📁 Fichiers générés : {len(wav_files)}")
    for f in sorted(wav_files):
        size = os.path.getsize(os.path.join(OUTPUT_DIR, f)) / 1024
        print(f"  - {f} ({size:.1f} KB)")
    
    print("\n✓ Phase 2 test complete!")
    print("  → Prêt pour Phase 3 (GUI) ?\n")


if __name__ == "__main__":
    main()
