# 📦 LISTE COMPLÈTE DES FICHIERS - Phase 1

Vous avez reçu **7 fichiers** pour démarrer votre projet Audio Synthesizer :

## ✅ Fichiers Python (à placer dans le dossier principal)

### 1. **config.py** ⚙️
- Configuration centralisée de l'app
- Constantes pour audio (44.1kHz, 16-bit, Mono)
- Structure extensible pour upgrades futur
- À ne pas modifier sauf besoins spécifiques

### 2. **synthesis.py** 🔊
- Classe `SoundGenerator`
- Génère des sons à partir de fonctions mathématiques
- Ajoute/supprime des fonctions
- Normalise automatiquement pour éviter distorsions
- C'est le cœur de la synthèse

### 3. **audio.py** 🎵
- Classe `AudioPlayer`
- Gère la sauvegarde/chargement des fichiers WAV
- Conversion float ↔ int16
- Validation du signal audio

### 4. **main.py** ▶️
- Tests et exemples pour Phase 1
- Génère 4 fichiers WAV de test
- Exécuter avec : `python main.py`
- Bon point de départ pour comprendre le code

---

## 📄 Fichiers Documentation

### 5. **README.md** 📚
- Guide complet du projet
- Mode d'emploi détaillé
- Structure du projet expliquée
- Dépannage et astuces

### 6. **ROADMAP.md** 🗓️
- Planification des Phase 2-5
- Conseils de développement
- Code exemple pour chaque phase
- Checklist de travail

### 7. **QUICKSTART.md** 🚀
- Démarrage en 5 minutes
- Exemples simples amusants
- Troubleshooting rapide
- Inspiration pour créer des sons

---

## 📋 Fichiers Configuration

### 8. **requirements.txt** 📦
- Dépendances pour `pip install`
- Commenté par phase (what to uncomment)
- Phase 1 : numpy, scipy seulement

### 9. **.gitignore** 🔐
- Pour le contrôle de version Git
- Ignore les fichiers inutiles (output/, cache/, etc.)

---

## 🗂️ Structurez ainsi votre dossier

```
audio_synthesizer/
│
├── config.py              ← À créer
├── synthesis.py           ← À créer
├── audio.py              ← À créer
├── main.py               ← À créer
│
├── README.md             ← À lire en premier
├── QUICKSTART.md         ← Démarrage rapide
├── ROADMAP.md            ← Pour les phases suivantes
│
├── requirements.txt      ← Pour `pip install`
├── .gitignore           ← Pour Git (optionnel)
│
├── output/              ← Créé automatiquement
│   ├── test_01_sine.wav
│   ├── test_02_combined.wav
│   ├── test_03_custom_domain.wav
│   └── test_04_normalized.wav
│
└── presets/             ← Créé automatiquement (Phase 5)
```

---

## 🚀 Démarrage en 30 secondes

```bash
# 1. Installation
pip install -r requirements.txt

# 2. Test
python main.py

# 3. Écoutez
output/test_01_sine.wav  # Ouvrir avec lecteur audio
```

---

## 💡 Points clés à retenir

### Le workflow
1. Créer un `SoundGenerator`
2. Ajouter des fonctions avec `add_function()`
3. Générer l'audio avec `generate_audio()`
4. Sauvegarder avec `AudioPlayer.save_wav()`

### Les variables
- **`x`** : variable temporelle normalisée (défaut : [0, 2π])
- **`amplitude`** : volume (0.0 à 1.0)

### Les fichiers générés
- Format : WAV (44.1 kHz, 16-bit, Mono)
- Dossier : `output/`
- Écoutables avec n'importe quel lecteur audio

### Prochaines étapes
- Lire : QUICKSTART.md (5 min)
- Coder : mon_son.py personnalisé
- Quand prêt : Phase 2 (parser + GUI)

---

## ❓ Questions fréquentes

**Q: Par où commencer ?**
R: Lire QUICKSTART.md, puis exécuter `python main.py`

**Q: Comment créer mon propre son ?**
R: Voir l'exemple dans QUICKSTART.md

**Q: Quand passer à Phase 2 ?**
R: Quand Phase 1 est confortable (peut être tout de suite!)

**Q: Quel est le srand défaut de Phase 1 ?**
R: Le parser utilise `eval()` (moins sûr). Phase 2 utilise `sympy`.

---

## 📞 Besoin d'aide ?

1. Consultez les **docstrings** dans le code
2. Lisez la section correspondante du **README.md**
3. Cherchez dans le **QUICKSTART.md**
4. Vérifiez la **ROADMAP.md** pour les détails techniques

---

## ✨ À ce stade vous pouvez :

✅ Générer des sons à partir de fonctions mathématiques  
✅ Combiner plusieurs fonctions  
✅ Personnaliser le domaine temporel  
✅ Sauvegarder en fichiers WAV  
✅ Prévisualiser les courbes  
✅ Normaliser automatiquement les signaux  

## 🎯 Prochains pouvoirs (Phase 2+) :

🔄 Parser d'expressions plus robuste  
🖥️ Interface graphique pour contrôler la synthèse  
🎚️ Égaliseur FFT en temps réel  
🎵 Séries de Fourier pour fonctions arbitraires  
💾 Système de presets JSON  

---

**Vous êtes prêt ! Commencez par QUICKSTART.md et amusez-vous ! 🎶**