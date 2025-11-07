# 🔧 CORRECTION - Pourquoi pas de son ?

## 🎯 Le problème

Dans la version initiale, `x` représentait le temps **normalisé** [0, 2π], ce qui créait des fréquences **extrêmement basses**.

**Exemple** : Avec `sin(x)` sur 5 secondes
- `x` va de 0 à 2π en 5 secondes
- Cela fait UNE oscillation en 5 secondes
- Fréquence = 1/5 = **0.2 Hz** ❌ (inaudible!)

L'oreille humaine n'entend que **20 Hz à 20 kHz**.

---

## ✅ La solution

**`x` = temps réel en secondes** (pas normalisé)

Maintenant :
- `x` va de 0 à `duration` (en secondes)
- Pour générer 440 Hz : `sin(2*pi*440*x)` ✓

---

## 📝 Comment utiliser

### Formule générale pour une note

```
sin(2*pi*frequence*x)
```

Où :
- `2*pi` = conversion radians
- `frequence` = fréquence en Hz
- `x` = temps en secondes

### Exemples

| Fréquence | Expression | Note |
|-----------|-----------|------|
| 440 Hz | `sin(2*pi*440*x)` | La4 (standard pitch) |
| 261.63 Hz | `sin(2*pi*261.63*x)` | Do4 (Middle C) |
| 880 Hz | `sin(2*pi*880*x)` | La5 (une octave plus haut) |
| 220 Hz | `sin(2*pi*220*x)` | La3 (une octave plus bas) |

### Utilisation dans votre code

```python
from synthesis_fixed import SoundGenerator

# Générer La4 (440 Hz)
gen = SoundGenerator(duration=2.0)
gen.add_function("sin(2*pi*440*x)", amplitude=0.8)
audio = gen.generate_audio()
```

---

## 🎵 Fréquences des notes musicales

Classe `MusicalNotes` disponible dans `synthesis_fixed.py` :

```python
from synthesis_fixed import MusicalNotes

MusicalNotes.A4      # 440 Hz
MusicalNotes.C4      # 261.63 Hz (Do4)
MusicalNotes.E4      # 329.63 Hz (Mi4)
MusicalNotes.G4      # 392.00 Hz (Sol4)
MusicalNotes.A5      # 880 Hz (La5)
```

Utilisation :
```python
gen.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)")
```

---

## 🔍 Comparaison : Avant vs Après

### ❌ AVANT (Version initiale)
```python
gen = SoundGenerator(duration=5.0)
gen.add_function("sin(x)")  # x = [0, 2π]
# → Fréquence = 0.2 Hz → INAUDIBLE
```

### ✅ APRÈS (Version corrigée)
```python
gen = SoundGenerator(duration=5.0)
gen.add_function("sin(2*pi*440*x)")  # x = [0, 5] en secondes
# → Fréquence = 440 Hz → AUDIBLE ✓
```

---

## 🚀 Migration vers la version corrigée

### Étape 1 : Remplacer les fichiers

Remplacez :
- `synthesis.py` → `synthesis_fixed.py`
- `main.py` → `main_fixed.py`

Ou renommez directement :
```bash
mv synthesis.py synthesis_old.py
mv synthesis_fixed.py synthesis.py

mv main.py main_old.py
mv main_fixed.py main.py
```

### Étape 2 : Adapter votre code

**Avant** :
```python
gen = SoundGenerator()
gen.set_time_domain(0, 4*np.pi)
gen.add_function("sin(x)")
```

**Après** :
```python
gen = SoundGenerator(duration=2.0)
gen.add_function("sin(2*pi*440*x)")  # Pas besoin de set_time_domain
```

### Étape 3 : Tester

```bash
python main.py
```

Tous les fichiers WAV devraient maintenant être **audibles** ! 🎵

---

## 📚 Exemples pratiques

### Son simple (La4)
```python
gen = SoundGenerator(duration=1.0)
gen.add_function("sin(2*pi*440*x)", amplitude=0.8)
audio = gen.generate_audio()
```

### Accord (Do Majeur)
```python
gen = SoundGenerator(duration=1.0)
gen.add_function("sin(2*pi*261.63*x)", amplitude=0.3)  # Do4
gen.add_function("sin(2*pi*329.63*x)", amplitude=0.3)  # Mi4
gen.add_function("sin(2*pi*392.00*x)", amplitude=0.3)  # Sol4
audio = gen.generate_audio()
```

### Onde riche (approximation triangulaire)
```python
gen = SoundGenerator(duration=2.0)
freq = 220
gen.add_function(f"sin(2*pi*{freq}*x)", amplitude=0.5)
gen.add_function(f"sin(2*pi*{freq*3}*x)/9", amplitude=0.3)
gen.add_function(f"sin(2*pi*{freq*5}*x)/25", amplitude=0.2)
audio = gen.generate_audio()
```

### Balayage de fréquences (Sweep)
```python
gen = SoundGenerator(duration=2.0)
# Fréquence augmente de 200 à 800 Hz
gen.add_function("sin(2*pi*(200 + 300*x)*x)", amplitude=0.7)
audio = gen.generate_audio()
```

---

## ⚠️ Points importants

1. **Toujours utiliser `2*pi*freq*x`** pour les fréquences réelles
2. **`x` est en secondes** (0 à `duration`)
3. **Amplitude** entre 0.0 et 1.0 (normalisation auto si > 1)
4. **Les fonctions s'additionnent** pour créer des sons complexes

---

## 🎯 Résumé

| Aspect | Avant | Après |
|--------|-------|-------|
| `x` range | [0, 2π] normalisé | [0, duration] en secondes |
| Formule | `sin(x)` | `sin(2*pi*freq*x)` |
| Fréquence | 0.2 Hz ❌ | 440 Hz ✓ |
| Son | Inaudible | Parfaitement audible |
| Utilisation | `set_time_domain()` | Directe |

---

## ✨ Maintenant ça marche !

Vous pouvez créer :
✅ Des notes simples  
✅ Des accords  
✅ Des mélodies  
✅ Des formes d'ondes complexes  
✅ Des effets (sweeps, modulations, etc.)

**Amusez-vous ! 🎶**