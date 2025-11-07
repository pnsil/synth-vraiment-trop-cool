# 🚀 QUICK START - Audio Synthesizer Phase 1

## 5 minutes pour commencer

### Étape 1 : Installer

```bash
# Créer un dossier pour le projet
mkdir audio_synthesizer
cd audio_synthesizer

# Copier tous les fichiers Python ici
# - config.py
# - synthesis.py
# - audio.py
# - main.py

# Installer les dépendances
pip install numpy scipy
```

### Étape 2 : Tester

```bash
python main.py
```

✅ Vous devriez voir 4 fichiers `.wav` créés dans `output/`

### Étape 3 : Écouter

Ouvrez `output/test_01_sine.wav` avec votre lecteur audio préféré ! 🎵

---

## Votre premier son personnalisé (2 minutes)

Créez un fichier `mon_son.py` :

```python
from synthesis import SoundGenerator
from audio import AudioPlayer

# Créer un générateur (3 secondes)
gen = SoundGenerator(duration=3.0)

# Ajouter une sinusoïde
gen.add_function("sin(2*x)", amplitude=0.8)

# Ajouter une cosinus
gen.add_function("0.5*cos(4*x)", amplitude=0.5)

# Générer le son
audio = gen.generate_audio()

# Sauvegarder
player = AudioPlayer()
player.save_wav("mon_premier_son.wav", audio)

print("✓ Fichier créé : output/mon_premier_son.wav")
```

Puis :
```bash
python mon_son.py
```

Et écoutez votre création ! 🎶

---

## Testez différentes expressions

Modifiez la fonction et réécoutez ! Exemples amusants :

### Son grave et profond
```python
gen.add_function("sin(0.5*x)", amplitude=1.0)
gen.set_time_domain(0, 6*np.pi)
```

### Son fluctuant
```python
gen.add_function("sin(x)*cos(0.1*x)", amplitude=0.8)
```

### Son complexe
```python
gen.add_function("sin(x)", amplitude=0.4)
gen.add_function("0.3*cos(2*x)", amplitude=0.3)
gen.add_function("0.2*sin(4*x)", amplitude=0.2)
```

### Son exponentiel
```python
gen.set_time_domain(0, 4)
gen.add_function("exp(-x)*sin(10*x)", amplitude=0.7)
```

---

## 📝 Rappels importants

### Variable `x`
- `x` c'est le temps normalisé
- Par défaut : de 0 à 2π
- Vous pouvez changer avec `set_time_domain(a, b)`

### Amplitude
- De 0.0 à 1.0
- 0.5 = moitié du volume
- 1.0 = volume maximum

### N'oubliez pas...
```python
import numpy as np  # Pour utiliser np.pi
```

---

## 🎯 Prochaine étape

Une fois confortable avec Phase 1, passez à **Phase 2** :
- Parser d'expressions plus sûr
- Meilleure gestion d'erreurs
- Support de plus de fonctions

Consultez `ROADMAP.md` pour les détails !

---

## 💡 Astuces

### Générer une note musicale (A4 = 440 Hz)
```python
# A4 = 440 Hz = 1 oscillation complète
gen = SoundGenerator(duration=1.0)
gen.set_time_domain(0, 2*np.pi)
gen.add_function("sin(x)", amplitude=0.8)

# Son de 1 seconde
player.save_wav("note_a4.wav", gen.generate_audio())
```

### Imprimer les infos du signal
```python
info = gen.get_signal_info()
for key, value in info.items():
    print(f"{key}: {value}")
```

### Visualiser la courbe (avec matplotlib)
```python
import matplotlib.pyplot as plt

x, y = gen.get_waveform_preview(100)
plt.plot(x, y)
plt.xlabel("Temps normalisé")
plt.ylabel("Amplitude")
plt.title("Forme d'onde")
plt.grid()
plt.show()
```

---

## ❓ Problèmes courants

**Q: Les fichiers WAV sont énormes!**  
R: Normal, c'est du WAV 44.1kHz 16-bit Mono. Un fichier de 3s = ~265 KB.

**Q: Le son est distordu**  
R: L'amplitude des fonctions combinées dépasse [-1, 1]. Le code normalise automatiquement.

**Q: Erreur "x is not defined"**  
R: Utilisez `"sin(x)"` pas `"sin(time)"`. La variable est toujours `x`.

**Q: Pas de fichier généré**  
R: Vérifiez que le dossier `output/` existe et a les permissions d'écriture.

---

## 🎵 Inspiration

Essayez ces sons fun :

```python
# Son de micro-ondes
gen.set_time_domain(0, 10*np.pi)
gen.add_function("sin(20*x)*exp(-x/5)", amplitude=0.6)

# Son spacial
gen.set_time_domain(0, 8*np.pi)
gen.add_function("sin(x)*cos(0.2*x)", amplitude=0.7)

# Son robot
gen.set_time_domain(0, 4*np.pi)
gen.add_function("sqrt(abs(sin(4*x)))*cos(x)", amplitude=0.5)
```

---

**Prêt ? Lancez `python mon_son.py` et créez votre premier son ! 🎶**