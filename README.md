# Audio Synthesizer - Phase 1 : Structure de base

## 📋 Présentation

Ceci est le début de votre projet **Audio Synthesizer** - une application Python pour créer des sons WAV à partir de fonctions mathématiques et de transformées de Fourier.

**Phase 1** est dédiée à la structure fondamentale et à la synthèse audio de base.

## 🏗️ Structure du projet

```
audio_synthesizer/
├── config.py              # ⚙️ Configuration globale
├── synthesis.py           # 🔊 Générateur de sons
├── audio.py              # 🎵 Gestion WAV/Audio
├── main.py               # ▶️ Tests et point d'entrée
├── README.md             # 📚 Ce fichier
├── output/               # 📁 Fichiers WAV générés
└── presets/              # 📁 Fichiers de presets (futur)
```

## 🚀 Installation et démarrage

### Prérequis

- Python 3.8+
- NumPy
- SciPy

### Installation des dépendances

```bash
pip install numpy scipy
```

### Lancer les tests Phase 1

```bash
python main.py
```

Cela générera 5 fichiers WAV de test dans le dossier `output/` :
- `test_01_sine.wav` - Sinusoïde simple
- `test_02_combined.wav` - Combinaison de fonctions
- `test_03_custom_domain.wav` - Domaine temporel personnalisé
- `test_04_normalized.wav` - Normalisation automatique

## 📖 Guide d'utilisation rapide

### Créer un son simple

```python
from synthesis import SoundGenerator
from audio import AudioPlayer

# Créer un générateur (5 secondes par défaut)
generator = SoundGenerator(duration=5.0)

# Ajouter une fonction (variable x)
generator.add_function("sin(x)", amplitude=0.8)

# Générer le signal audio
audio = generator.generate_audio()

# Sauvegarder en WAV
player = AudioPlayer()
player.save_wav("mon_son.wav", audio)
```

### Combiner plusieurs fonctions

```python
generator = SoundGenerator(duration=3.0)
generator.add_function("sin(2*x)", amplitude=0.6)
generator.add_function("0.5*cos(4*x)", amplitude=0.4)
generator.add_function("0.3*sin(6*x)", amplitude=0.3)

audio = generator.generate_audio()
```

### Définir un domaine temporel personnalisé

```python
generator.set_time_domain(0, 4*np.pi)  # Au lieu du défaut [0, 2π]
```

### Fonctions mathématiques disponibles

Vous pouvez utiliser :
- Trigonométriques : `sin(x)`, `cos(x)`, `tan(x)`
- Exponentielles : `exp(x)`
- Logarithmiques : `log(x)`
- Autres : `sqrt(x)`, `abs(x)`
- Constantes : `pi`, `e`

Exemples :
```python
generator.add_function("sin(2*pi*x)")
generator.add_function("exp(-x/10)*cos(5*x)")
generator.add_function("sqrt(abs(x))*sin(x)")
```

## 🔧 Modules expliqués

### `config.py`
Contient toutes les constantes globales :
- Fréquence d'échantillonnage : 44.1 kHz (16-bit, Mono)
- Durée par défaut : 5 secondes
- Chemins des dossiers
- **Structure extensible pour futures améliorations** (24-bit, 96 kHz, stéréo)

### `synthesis.py`
La classe `SoundGenerator` :
- `add_function(expression, amplitude)` - Ajouter une fonction
- `set_time_domain(a, b)` - Définir l'intervalle de répétition
- `generate_audio()` - Générer le signal audio
- `get_waveform_preview(num_points)` - Courbe pour visualisation
- Normalisation automatique pour éviter les distorsions

### `audio.py`
La classe `AudioPlayer` :
- `save_wav(filename, audio_data)` - Sauvegarder en WAV
- `load_wav(filename)` - Charger un WAV
- `normalize_audio()` / `denormalize_audio()` - Conversions float ↔ int16
- Gestion des répertoires automatique

### `main.py`
Tests et exemples d'utilisation.

## ✨ Résultats

Tous les fichiers WAV générés sont :
- **Format** : WAV (PCM)
- **Fréquence d'échantillonnage** : 44 100 Hz (44.1 kHz)
- **Profondeur** : 16-bit
- **Canaux** : Mono
- **Dossier** : `output/`

## 🎯 Prochaines étapes

**Phase 2** (Synthèse + Expression parser) :
- Parser les expressions avec `sympy` (plus sécurisé que `eval()`)
- Meilleure gestion des erreurs mathématiques

**Phase 3** (GUI) :
- Interface PyQt6 pour ajouter les fonctions
- Visualisation live de la courbe avec Matplotlib
- Sliders pour modifier les paramètres

**Phase 4** (EQ) :
- FFT et IFFT pour le traitement fréquentiel
- Égaliseur avec bandes de fréquences
- Prévisualisation temps réel

**Phase 5** (Séries de Fourier + Presets) :
- Système de presets JSON
- Support des séries de Fourier pour fonctions non-périodiques

## 📝 Notes importantes

1. **Variable `x`** : Dans vos expressions, `x` représente le temps normalisé sur `[a, b]`
   - Par défaut : `[0, 2π]`
   - Modifiable avec `set_time_domain(a, b)`

2. **Amplitude** : L'amplitude des fonctions individuelles est multipliée
   - Le signal final est normalisé pour éviter les distorsions
   - Si trop fort, un message d'avertissement s'affiche

3. **Fichiers WAV** : Les fichiers sont écrits directement avec SciPy
   - Pas de dépendances externes complexes
   - Format standard compatible avec tous les lecteurs

## 🐛 Dépannage

**Erreur "expression invalide"** :
- Vérifiez que vous n'avez pas de typo dans la fonction
- Exemple : `sin(2*x)` ✓, `sin(2x)` ✗ (manque `*`)

**Son distordu** :
- Les amplitudes trop fortes sont normalisées automatiquement
- Si plusieurs fonctions = plus fort, normal que ça soit normalisé

**Pas de fichier WAV créé** :
- Vérifiez que le dossier `output/` a les permissions d'écriture
- Vérifiez que le nom du fichier ne contient pas de caractères invalides

## 💡 Astuces

Pour tester rapidement :
```bash
python -c "from main import main; main()"
```

Pour créer un graphique rapide (avec matplotlib) :
```python
import matplotlib.pyplot as plt
from synthesis import SoundGenerator

gen = SoundGenerator()
gen.add_function("sin(x)")
x, y = gen.get_waveform_preview()
plt.plot(x, y)
plt.show()
```

## 📞 Support

Des questions ? Consultez les commentaires dans le code - ils sont bien documentés !

---

**Bon courage pour le développement ! 🎶**