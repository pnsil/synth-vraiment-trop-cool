# ============================================================================
# Synthesis Module - Génération de sons à partir de fonctions mathématiques
# ============================================================================
import numpy as np
from config import *


class SoundGenerator:
    """
    Génère des sons audio à partir de fonctions mathématiques.
    
    Exemple d'usage :
        gen = SoundGenerator(duration=5.0)
        gen.add_function("sin(2*x)")
        gen.add_function("0.5*cos(4*x)")
        audio = gen.generate_audio()
    """
    
    def __init__(self, sample_rate=SAMPLE_RATE, duration=DEFAULT_DURATION, 
                 time_domain=[0, 2*np.pi]):
        """
        Initialise le générateur.
        
        Args:
            sample_rate: fréquence d'échantillonnage en Hz
            duration: durée du son en secondes
            time_domain: intervalle [a, b] sur lequel définir les fonctions
        """
        self.sample_rate = sample_rate
        self.duration = duration
        self.time_domain = time_domain  # [a, b]
        self.functions = []  # Liste des (expression, amplitude)
        self.num_samples = int(sample_rate * duration)
        
    def add_function(self, expression, amplitude=1.0):
        """
        Ajoute une fonction mathématique au signal.
        
        Args:
            expression: chaîne de caractères (ex: "sin(2*x)", "cos(4*x)", etc.)
            amplitude: facteur d'amplitude (0.0 à 1.0)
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
    
    def set_time_domain(self, a, b):
        """
        Définit l'intervalle de répétition de la fonction.
        
        Args:
            a, b: intervalle [a, b]
        """
        if a >= b:
            raise ValueError(f"Intervalle invalide : {a} >= {b}")
        self.time_domain = [a, b]
        print(f"✓ Domaine temporel défini : [{a}, {b}]")
    
    def _evaluate_expression(self, expression, x_values):
        """
        Évalue une expression mathématique.
        
        POUR MAINTENANT : Utilise eval() avec les fonctions numpy disponibles.
        À l'avenir : Utiliser sympy.parsing pour plus de sécurité.
        
        Args:
            expression: chaîne (ex: "sin(2*x)")
            x_values: array numpy des valeurs x
            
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
            'sqrt': np.sqrt,
            'abs': np.abs,
            'x': x_values,  # La variable x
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
        
        # Créer l'axe temporel normalisé [a, b]
        a, b = self.time_domain
        x = np.linspace(a, b, self.num_samples, endpoint=False, dtype=np.float32)
        
        # Initialiser le signal
        audio = np.zeros(self.num_samples, dtype=np.float32)
        
        # Ajouter chaque fonction
        for expression, amplitude in self.functions:
            y = self._evaluate_expression(expression, x)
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
            tuple (x_points, y_points) pour matplotlib
        """
        a, b = self.time_domain
        x = np.linspace(a, b, num_points, endpoint=False)
        
        # Initialiser la courbe
        y = np.zeros(num_points)
        
        # Ajouter chaque fonction
        for expression, amplitude in self.functions:
            y += amplitude * self._evaluate_expression(expression, x)
        
        # Normaliser
        max_val = np.max(np.abs(y))
        if max_val > 1.0:
            y = y / (max_val * 1.05)
        
        return x, y
    
    def get_signal_info(self):
        """Retourne des informations sur le signal généré."""
        info = {
            'sample_rate': self.sample_rate,
            'duration': self.duration,
            'num_samples': self.num_samples,
            'time_domain': self.time_domain,
            'num_functions': len(self.functions),
            'functions': [f"{amp:.2f}*({expr})" for expr, amp in self.functions]
        }
        return info


# ============================================================================
# Exemples de test (à exécuter pour tester la Phase 1)
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("TEST : SoundGenerator - Phase 1")
    print("=" * 60)
    
    # Test 1 : Sinusoïde simple
    print("\n[Test 1] Sinusoïde simple")
    gen = SoundGenerator(duration=2.0)
    gen.add_function("sin(x)")
    audio1 = gen.generate_audio()
    print(f"Généré : {len(audio1)} samples, min={np.min(audio1):.3f}, max={np.max(audio1):.3f}")
    
    # Test 2 : Combinaison de fonctions
    print("\n[Test 2] Combinaison de fonctions")
    gen2 = SoundGenerator(duration=2.0)
    gen2.add_function("sin(x)", amplitude=0.7)
    gen2.add_function("0.5*cos(2*x)", amplitude=0.5)
    gen2.add_function("0.3*sin(3*x)", amplitude=0.3)
    audio2 = gen2.generate_audio()
    print(f"Généré : {len(audio2)} samples, min={np.min(audio2):.3f}, max={np.max(audio2):.3f}")
    
    # Afficher les infos
    print("\nInfos du signal :")
    for key, value in gen2.get_signal_info().items():
        print(f"  {key}: {value}")
    
    # Test 3 : Prévisualisation
    print("\n[Test 3] Prévisualisation")
    x_prev, y_prev = gen2.get_waveform_preview(100)
    print(f"Courbe de prévisualisation : {len(x_prev)} points")
    print(f"  x range: [{x_prev[0]:.2f}, {x_prev[-1]:.2f}]")
    print(f"  y range: [{np.min(y_prev):.3f}, {np.max(y_prev):.3f}]")
    
    print("\n✓ Tests terminés!")