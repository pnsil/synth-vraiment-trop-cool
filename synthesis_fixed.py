# ============================================================================
# Synthesis Module - Génération de sons à partir de fonctions mathématiques
# VERSION CORRIGÉE - x = temps réel en secondes
# ============================================================================
import numpy as np
from config import *


class SoundGenerator:
    """
    Génère des sons audio à partir de fonctions mathématiques.
    
    IMPORTANT : x = temps réel en secondes (0 à duration)
    
    Exemples :
        gen = SoundGenerator(duration=2.0)
        gen.add_function("sin(2*pi*440*x)")  # La4 à 440 Hz
        gen.add_function("0.5*sin(2*pi*880*x)")  # La5 (octave supérieure)
        audio = gen.generate_audio()
    """
    
    def __init__(self, sample_rate=SAMPLE_RATE, duration=DEFAULT_DURATION):
        """
        Initialise le générateur.
        
        Args:
            sample_rate: fréquence d'échantillonnage en Hz
            duration: durée du son en secondes
        """
        self.sample_rate = sample_rate
        self.duration = duration
        self.functions = []  # Liste des (expression, amplitude)
        self.num_samples = int(sample_rate * duration)
        
    def add_function(self, expression, amplitude=1.0):
        """
        Ajoute une fonction mathématique au signal.
        
        Args:
            expression: chaîne de caractères 
                        (ex: "sin(2*pi*440*x)", "cos(2*pi*880*x)", etc.)
            amplitude: facteur d'amplitude (0.0 à 1.0)
            
        Note : x = temps réel en secondes de 0 à duration
        """
        if amplitude < 0 or amplitude > 1.0:
            print(f"⚠ Amplitude {amplitude} en dehors de [0, 1], clipping à [0, 1]")
            amplitude = max(0, min(1.0, amplitude))
        
        self.functions.append((expression, amplitude))
        print(f"✓ Fonction ajoutée : {amplitude:.2f} * ({expression})")
    
    def clear_functions(self):
        """Supprime toutes les fonctions."""
        self.functions.clear()
        print("✓ Toutes les fonctions ont été supprimées")
    
    def _evaluate_expression(self, expression, x_values):
        """
        Évalue une expression mathématique.
        
        Args:
            expression: chaîne (ex: "sin(2*pi*440*x)")
            x_values: array numpy du temps en secondes
            
        Returns:
            array numpy des valeurs y
        """
        # Créer un contexte sécurisé avec les fonctions math/numpy
        safe_dict = {
            'sin': np.sin,
            'cos': np.cos,
            'tan': np.tan,
            'exp': np.exp,
            'log': np.log,
            'log10': np.log10,
            'sqrt': np.sqrt,
            'abs': np.abs,
            'x': x_values,  # x = temps en secondes
            't': x_values,  # Alias pour temps
            'pi': np.pi,
            'e': np.e,
        }
        
        try:
            result = eval(expression, {"__builtins__": {}}, safe_dict)
            return np.array(result, dtype=np.float32)
        except Exception as e:
            print(f"✗ Erreur lors de l'évaluation de '{expression}' : {e}")
            return np.zeros_like(x_values)
    
    def generate_audio(self):
        """
        Génère le signal audio à partir des fonctions ajoutées.
        
        Returns:
            numpy array du signal audio (float dans [-1, 1])
        """
        if not self.functions:
            print("⚠ Aucune fonction définie, générant silence...")
            return np.zeros(self.num_samples, dtype=np.float32)
        
        # Créer l'axe temporel réel : 0 à duration en secondes
        t = np.linspace(0, self.duration, self.num_samples, endpoint=False, dtype=np.float32)
        
        # Initialiser le signal
        audio = np.zeros(self.num_samples, dtype=np.float32)
        
        # Ajouter chaque fonction
        for expression, amplitude in self.functions:
            y = self._evaluate_expression(expression, t)
            audio += amplitude * y
        
        # Normaliser pour éviter les distorsions
        max_val = np.max(np.abs(audio))
        if max_val > 1.0:
            print(f"⚠ Signal normalisé (pic : {max_val:.2f})")
            audio = audio / (max_val * 1.05)  # Petite marge
        
        return np.clip(audio, -1.0, 1.0).astype(np.float32)
    
    def get_waveform_preview(self, num_points=2000):
        """
        Génère une version basse résolution de la courbe pour la visualisation.
        
        Args:
            num_points: nombre de points à générer
            
        Returns:
            tuple (x_points en secondes, y_points)
        """
        t = np.linspace(0, self.duration, num_points, endpoint=False)
        
        # Initialiser la courbe
        y = np.zeros(num_points)
        
        # Ajouter chaque fonction
        for expression, amplitude in self.functions:
            y += amplitude * self._evaluate_expression(expression, t)
        
        # Normaliser
        max_val = np.max(np.abs(y))
        if max_val > 1.0:
            y = y / (max_val * 1.05)
        
        return t, y
    
    def get_signal_info(self):
        """Retourne des informations sur le signal généré."""
        info = {
            'sample_rate': self.sample_rate,
            'duration': self.duration,
            'num_samples': self.num_samples,
            'num_functions': len(self.functions),
            'functions': [f"{amp:.2f}*({expr})" for expr, amp in self.functions],
            'time_unit': 'secondes (0 à duration)',
            'variable': 'x ou t'
        }
        return info


# ============================================================================
# EXEMPLES DE NOTES MUSICALES
# ============================================================================

class MusicalNotes:
    """Fréquences des notes musicales (notation scientifique)"""
    
    # Octave 3
    A3 = 220.00
    
    # Octave 4 (La4 = standard pitch A4 = 440 Hz)
    C4 = 261.63
    D4 = 293.66
    E4 = 329.63
    F4 = 349.23
    G4 = 392.00
    A4 = 440.00
    B4 = 493.88
    
    # Octave 5
    C5 = 523.25
    D5 = 587.33
    E5 = 659.25
    F5 = 698.46
    G5 = 783.99
    A5 = 880.00
    B5 = 987.77


# ============================================================================
# Tests
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("TEST : SoundGenerator VERSION CORRIGÉE")
    print("=" * 70)
    
    # Test 1 : Note La4 (440 Hz)
    print("\n[Test 1] La4 à 440 Hz (1 seconde)")
    gen = SoundGenerator(duration=1.0)
    gen.add_function("sin(2*pi*440*x)", amplitude=0.8)
    
    audio1 = gen.generate_audio()
    info = gen.get_signal_info()
    print(f"Généré : {len(audio1)} samples")
    print(f"Min: {np.min(audio1):.3f}, Max: {np.max(audio1):.3f}")
    
    # Test 2 : Accord Do-Mi-Sol (Do Majeur)
    print("\n[Test 2] Accord Do Majeur (1 seconde)")
    gen2 = SoundGenerator(duration=1.0)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)", amplitude=0.3)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.E4}*x)", amplitude=0.3)
    gen2.add_function(f"sin(2*pi*{MusicalNotes.G4}*x)", amplitude=0.3)
    
    audio2 = gen2.generate_audio()
    print(f"Généré : {len(audio2)} samples")
    print(f"Min: {np.min(audio2):.3f}, Max: {np.max(audio2):.3f}")
    
    # Test 3 : Onde carrée approximée (harmoniques)
    print("\n[Test 3] Onde carrée approximée (1 seconde)")
    gen3 = SoundGenerator(duration=1.0)
    freq = 220  # La3
    gen3.add_function(f"sin(2*pi*{freq}*x)", amplitude=0.5)
    gen3.add_function(f"sin(2*pi*{freq*3}*x)/3", amplitude=0.3)
    gen3.add_function(f"sin(2*pi*{freq*5}*x)/5", amplitude=0.2)
    
    audio3 = gen3.generate_audio()
    print(f"Généré : {len(audio3)} samples")
    print(f"Min: {np.min(audio3):.3f}, Max: {np.max(audio3):.3f}")
    
    print("\n✓ Tests terminés!")
