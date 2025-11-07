# 🎯 GUIDE DE DÉVELOPPEMENT - Audio Synthesizer

## État actuel : Phase 1 ✅ (Fondations)

Vous avez maintenant :
- ✅ Structure modulaire du projet
- ✅ Générateur de sons basique (`synthesis.py`)
- ✅ Gestion WAV (`audio.py`)
- ✅ Configuration centralisée (`config.py`)
- ✅ Tests et exemples (`main.py`)

## 🗓️ Roadmap détaillée

### Phase 2 : Parser d'expressions (2-3 heures)

**Objectif** : Remplacer `eval()` par un vrai parser mathématique

**À faire** :
```python
# Créer utils/expression_parser.py
# Utiliser sympy.parsing.sympy_parser

from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sympy import symbols, lambdify

class ExpressionParser:
    def __init__(self):
        self.x = symbols('x')
    
    def parse_and_compile(self, expression):
        # Parser la string
        # Convertir en fonction NumPy
        # Gérer les erreurs
        pass
```

**Avantages** :
- Plus sûr que `eval()`
- Meilleure gestion d'erreurs
- Support de plus de fonctions mathématiques

**Installation** :
```bash
pip install sympy
```

---

### Phase 3 : Interface GUI (4-6 heures)

**Objectif** : GUI PyQt6 pour contrôler la synthèse

**À faire** :
```
gui/
├── main_window.py        # Fenêtre principale
├── function_panel.py     # Zone pour ajouter fonctions
├── visualization.py      # Graphique matplotlib
├── playback_controls.py  # Play/Save buttons
└── styles.qss           # Feuille de styles (optionnel)
```

**Structure PyQt6 suggérée** :

```python
# gui/main_window.py
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QListWidget, QPushButton, 
                             QLineEdit, QDoubleSpinBox)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
import matplotlib.pyplot as plt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.generator = SoundGenerator()
        self.setup_ui()
    
    def setup_ui(self):
        # Créer widgets
        # Layout : gauche (contrôles), droite (graphique)
        pass
    
    def on_add_function(self):
        # Récupérer l'expression de QLineEdit
        # Ajouter au generator
        # Refresh graphique
        pass
    
    def update_plot(self):
        # Récupérer preview du generator
        # Afficher sur matplotlib
        pass
```

**Installation** :
```bash
pip install PyQt6 matplotlib
```

---

### Phase 4 : EQ en temps réel (3-4 heures)

**Objectif** : Égaliseur FFT avec 10 bandes

**À faire** :
```python
# core/equalizer.py

class EqualizerDSP:
    def __init__(self, num_bands=10, sample_rate=44100):
        # Créer les bandes de fréquences
        # Ex: [20Hz, 50Hz, 100Hz, 200Hz, 500Hz, 1kHz, 2kHz, 5kHz, 10kHz, 20kHz]
        self.bands = self._create_frequency_bands(num_bands)
    
    def apply_eq(self, audio_data, band_gains):
        """
        Applique l'EQ au signal audio.
        
        band_gains: array de 10 valeurs [-12dB to +12dB]
        """
        # FFT du signal
        # Isoler les bandes
        # Appliquer les gains
        # IFFT
        # Retourner le signal traité
        pass
    
    def _create_frequency_bands(self, num_bands):
        # Créer 10 bandes logarithmiques
        # De 20Hz à 20kHz
        pass
```

**Formules FFT** :
```python
import scipy.fft as fft

# FFT
spectrum = fft.fft(audio_data)
freqs = fft.fftfreq(len(audio_data), 1/sample_rate)

# Modifier les magnitudes selon band_gains

# IFFT
filtered_audio = fft.ifft(modified_spectrum).real
```

---

### Phase 5 : Séries de Fourier + Presets (3-4 heures)

**Objectif** : Support Fourier et système de presets JSON

**À faire** :
```python
# core/fourier.py

class FourierApproximator:
    def approximate(self, function_expr, interval, num_terms=50):
        """
        Approxime une fonction arbitraire par série de Fourier.
        
        Retourne les coefficients a0, a_n, b_n
        """
        pass
    
    def reconstruct(self, coefficients, x):
        """Reconstruit le signal à partir des coefficients."""
        pass

# utils/file_handler.py

class PresetManager:
    def save_preset(self, filename, generator_config):
        """
        Sauvegarde un preset JSON.
        
        Format :
        {
            "name": "Mon preset",
            "functions": [
                {"expression": "sin(2*x)", "amplitude": 0.8},
                {"expression": "cos(4*x)", "amplitude": 0.5}
            ],
            "time_domain": [0, 6.28],
            "duration": 5.0
        }
        """
        pass
    
    def load_preset(self, filename):
        """Charge et applique un preset."""
        pass
```

---

## 🎓 Conseils de développement

### Pour chaque phase :

1. **Écrivez les tests d'abord**
   ```python
   def test_parser():
       parser = ExpressionParser()
       result = parser.parse_and_compile("sin(2*x)")
       assert callable(result)
   ```

2. **Testez indépendamment**
   - Ne codez jamais 2 modules en même temps
   - Testez avec `python module_test.py`

3. **Refactorisez progressivement**
   - Phase 1 : basique marche
   - Phase 2 : ajouter validation
   - Phase 3 : ajouter GUI
   - etc.

4. **Documentez au fur et à mesure**
   - Docstrings pour chaque classe/fonction
   - Commentaires pour les sections complexes

---

## 🔨 Outils recommandés

| Outil | Usage |
|-------|-------|
| PyCharm | IDE (vous l'utilisez déjà) |
| pytest | Tests unitaires |
| black | Format code auto |
| pylint | Analyse statique |

Installation :
```bash
pip install pytest black pylint
```

Utilisation :
```bash
# Formatage
black synthesis.py audio.py config.py

# Tests
pytest test_synthesis.py

# Analyse
pylint synthesis.py
```

---

## 📊 Exemple d'architecture complète (Phase 5)

```
audio_synthesizer/
├── config.py                    # Config
├── main.py                      # Point d'entrée App
├── requirements.txt             # Dépendances pip
│
├── core/
│   ├── __init__.py
│   ├── synthesis.py            # Génération
│   ├── fourier.py              # Séries de Fourier
│   ├── audio.py                # Gestion WAV
│   └── equalizer.py            # EQ FFT
│
├── gui/
│   ├── __init__.py
│   ├── main_window.py          # Fenêtre principale
│   ├── function_panel.py       # Panel fonction
│   ├── equalizer_panel.py      # Panel EQ
│   ├── visualization.py        # Graphique
│   ├── playback_controls.py    # Controls
│   └── styles.qss              # Styles
│
├── utils/
│   ├── __init__.py
│   ├── expression_parser.py    # Parse sympy
│   ├── file_handler.py         # Presets JSON
│   └── validators.py           # Validation input
│
├── presets/
│   ├── default.json            # Preset par défaut
│   └── examples.json           # Exemples
│
├── output/                      # Fichiers WAV générés
├── tests/
│   ├── test_synthesis.py
│   ├── test_audio.py
│   ├── test_fourier.py
│   └── test_parser.py
│
└── docs/
    ├── INSTALL.md              # Installation
    ├── USER_GUIDE.md           # Guide utilisateur
    └── API.md                  # Documentation API
```

---

## ✅ Checklist Phase 1 - Démarrage

- [ ] Télécharger/créer les 4 fichiers Python
- [ ] Installer : `pip install numpy scipy`
- [ ] Tester : `python main.py`
- [ ] Écouter les fichiers WAV générés
- [ ] Lire le README.md
- [ ] Modifier `test_01_sine.wav` avec d'autres expressions
- [ ] Prêt pour Phase 2 ? ✨

---

## 🚀 Premier test à faire tout de suite

```python
# test_quick.py
from synthesis import SoundGenerator
from audio import AudioPlayer

gen = SoundGenerator(duration=3)
gen.add_function("sin(2*x) + 0.5*cos(4*x)")
audio = gen.generate_audio()

player = AudioPlayer()
player.save_wav("premier_test.wav", audio)

print("✓ Son créé ! Écoutez 'output/premier_test.wav'")
```

Exécuter :
```bash
python test_quick.py
```

Puis ouvrir `output/premier_test.wav` avec un lecteur audio ! 🎵

---

**Vous êtes prêt ! Passez à Phase 2 quand vous êtes à l'aise avec Phase 1. 💪**