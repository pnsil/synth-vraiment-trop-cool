# ============================================================================
# Synthesis Module - Phase 2
# Utilise ExpressionParser pour une synthèse audio plus robuste
# ============================================================================
import numpy as np
from expression_parser import ExpressionParser
from config import *


class SoundGenerator:
    """
    Génère des sons audio à partir de fonctions mathématiques.
    
    Utilise ExpressionParser (SymPy) pour parser les expressions.
    
    IMPORTANT : x = temps réel en secondes (0 à duration)
    
    Exemples :
        gen = SoundGenerator(duration=2.0)
        gen.add_function("sin(2*pi*440*x)")
        gen.add_function("0.5*cos(2*pi*880*x)")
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
        self.parser = ExpressionParser()
        self.parsed_functions = []  # Cache des fonctions compilées
        
    def add_function(self, expression, amplitude=1.0):
        """
        Ajoute une fonction mathématique au signal.
        
        Args:
            expression: chaîne de caractères 
                        (ex: "sin(2*pi*440*x)", "cos(2*pi*880*x)", etc.)
            amplitude: facteur d'amplitude (0.0 à 1.0)
            
        Raises:
            ValueError: si l'expression est invalide
            
        Note : x = temps réel en secondes de 0 à duration
        """
        # Valider et parser l'expression
        try:
            func = self.parser.parse(expression)
            self.parsed_functions.append((func, amplitude))
            self.functions.append((expression, amplitude))
            print(f"✓ Fonction ajoutée : {amplitude:.2f} * ({expression})")
        except ValueError as e:
            print(f"✗ Erreur : {e}")
            raise
    
    def clear_functions(self):
        """Supprime toutes les fonctions."""
        self.functions.clear()
        self.parsed_functions.clear()
        self.parser.clear_cache()
        print("✓ Toutes les fonctions ont été supprimées")
    
    def remove_function(self, index):
        """
        Supprime une fonction par son index.
        
        Args:
            index: position de la fonction à supprimer
        """
        if 0 <= index < len(self.functions):
            expr, amp = self.functions.pop(index)
            self.parsed_functions.pop(index)
            print(f"✓ Fonction supprimée : {amp:.2f} * ({expr})")
        else:
            print(f"✗ Index invalide : {index}")
    
    def generate_audio(self):
        """
        Génère le signal audio à partir des fonctions ajoutées.
        
        Returns:
            numpy array du signal audio (float dans [-1, 1])
        """
        if not self.parsed_functions:
            print("⚠ Aucune fonction définie, générant silence...")
            return np.zeros(self.num_samples, dtype=np.float32)
        
        # Créer l'axe temporel réel : 0 à duration en secondes
        t = np.linspace(0, self.duration, self.num_samples, 
                       endpoint=False, dtype=np.float32)
        
        # Initialiser le signal
        audio = np.zeros(self.num_samples, dtype=np.float32)
        
        # Ajouter chaque fonction
        for func, amplitude in self.parsed_functions:
            try:
                y = func(t).astype(np.float32)
                audio += amplitude * y
            except Exception as e:
                print(f"⚠ Erreur lors de l'évaluation : {e}")
                continue
        
        # Normaliser pour éviter les distorsions
        max_val = np.max(np.abs(audio))
        if max_val > 1.0:
            print(f"⚠ Signal normalisé (pic : {max_val:.2f})")
            audio = audio / (max_val * 1.05)
        
        return np.clip(audio, -1.0, 1.0).astype(np.float32)
    
    def get_waveform_preview(self, num_points=2000):
        """
        Génère une version basse résolution de la courbe pour la visualisation.
        
        Args:
            num_points: nombre de points à générer
            
        Returns:
            tuple (x_points en secondes, y_points)
        """
        if not self.parsed_functions:
            return np.array([]), np.array([])
        
        t = np.linspace(0, self.duration, num_points, endpoint=False)
        
        # Initialiser la courbe
        y = np.zeros(num_points)
        
        # Ajouter chaque fonction
        for func, amplitude in self.parsed_functions:
            try:
                y += amplitude * func(t)
            except Exception as e:
                print(f"⚠ Erreur de prévisualisation : {e}")
                continue
        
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
            'functions': [f"{amp:.2f}*({expr})" 
                         for expr, amp in self.functions],
            'time_unit': 'secondes (0 à duration)',
            'variable': 'x ou t'
        }
        return info
    
    def get_available_functions(self):
        """Retourne les fonctions mathématiques disponibles."""
        return self.parser.get_available_functions()
    
    def get_available_constants(self):
        """Retourne les constantes mathématiques disponibles."""
        return self.parser.get_available_constants()


# ============================================================================
# Classe pour les notes musicales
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
    print("TEST : SoundGenerator Phase 2 (avec ExpressionParser)")
    print("=" * 70)
    
    # Test 1 : Expression simple valide
    print("\n[Test 1] Expression simple valide")
    try:
        gen = SoundGenerator(duration=1.0)
        gen.add_function("sin(2*pi*440*x)", amplitude=0.8)
        audio = gen.generate_audio()
        print(f"✓ Signal généré : {len(audio)} samples")
    except Exception as e:
        print(f"✗ Erreur : {e}")
    
    # Test 2 : Expression invalide
    print("\n[Test 2] Expression invalide (doit être capturée)")
    try:
        gen = SoundGenerator(duration=1.0)
        gen.add_function("sin(invalid_func(x))", amplitude=0.8)
        print("✗ N'aurait pas dû passer")
    except ValueError as e:
        print(f"✓ Erreur capturée : {e}")
    
    # Test 3 : Plusieurs fonctions
    print("\n[Test 3] Plusieurs fonctions (accord)")
    try:
        gen = SoundGenerator(duration=1.0)
        gen.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)", amplitude=0.3)
        gen.add_function(f"sin(2*pi*{MusicalNotes.E4}*x)", amplitude=0.3)
        gen.add_function(f"sin(2*pi*{MusicalNotes.G4}*x)", amplitude=0.3)
        audio = gen.generate_audio()
        info = gen.get_signal_info()
        print(f"✓ Accord généré ({info['num_functions']} fonctions)")
    except Exception as e:
        print(f"✗ Erreur : {e}")
    
    # Test 4 : Prévisualisation
    print("\n[Test 4] Prévisualisation")
    try:
        gen = SoundGenerator(duration=1.0)
        gen.add_function("sin(2*pi*440*x)")
        x, y = gen.get_waveform_preview(100)
        print(f"✓ Prévisualisation : {len(x)} points")
        print(f"  Range x : [{x[0]:.2f}, {x[-1]:.2f}]")
        print(f"  Range y : [{np.min(y):.3f}, {np.max(y):.3f}]")
    except Exception as e:
        print(f"✗ Erreur : {e}")
    
    # Test 5 : Fonctions disponibles
    print("\n[Test 5] Fonctions disponibles")
    gen = SoundGenerator()
    print(f"  Fonctions : {gen.get_available_functions()}")
    print(f"  Constantes : {gen.get_available_constants()}")
    
    print("\n✓ Tests Phase 2 terminés!")
