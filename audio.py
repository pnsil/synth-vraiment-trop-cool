# ============================================================================
# Audio Module - Gestion des fichiers WAV et playback audio
# ============================================================================
import numpy as np
from scipy.io import wavfile
import os
from config import *


class AudioPlayer:
    """
    Gère la création, la sauvegarde et la lecture des fichiers audio WAV.
    """
    
    def __init__(self, sample_rate=SAMPLE_RATE, channels=CHANNELS):
        self.sample_rate = sample_rate
        self.channels = channels
        self.current_audio = None
        
    def normalize_audio(self, audio_data):
        """
        Normalise l'audio float [-1, 1] en int16 [-32768, 32767].
        
        Args:
            audio_data: numpy array de type float dans [-1, 1]
            
        Returns:
            numpy array de type int16
        """
        # Clamp les valeurs entre -1 et 1 pour éviter le clipping
        audio_data = np.clip(audio_data, NORMALIZED_MIN, NORMALIZED_MAX)
        
        # Convertir en int16
        audio_int16 = (audio_data * MAX_AMPLITUDE).astype(np.int16)
        
        return audio_int16
    
    def denormalize_audio(self, audio_data):
        """
        Dénormalise l'audio int16 en float [-1, 1].
        
        Args:
            audio_data: numpy array de type int16
            
        Returns:
            numpy array de type float dans [-1, 1]
        """
        audio_float = audio_data.astype(np.float32) / MAX_AMPLITUDE
        return audio_float
    
    def save_wav(self, filename, audio_data):
        """
        Sauvegarde les données audio en fichier WAV.
        
        Args:
            filename: chemin du fichier de sortie
            audio_data: numpy array de données audio (float dans [-1, 1])
        """
        # Créer le répertoire s'il n'existe pas
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        
        # Normaliser l'audio
        audio_int16 = self.normalize_audio(audio_data)
        
        # Construire le chemin complet
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        # Sauvegarder
        wavfile.write(filepath, self.sample_rate, audio_int16)
        print(f"✓ Fichier sauvegardé : {filepath}")
        
        return filepath
    
    def load_wav(self, filename):
        """
        Charge un fichier WAV.
        
        Args:
            filename: chemin du fichier
            
        Returns:
            tuple (sample_rate, audio_data en float [-1, 1])
        """
        sample_rate, audio_data = wavfile.read(filename)
        
        # Dénormaliser si c'est du int16
        if audio_data.dtype == np.int16:
            audio_data = self.denormalize_audio(audio_data)
        
        self.current_audio = audio_data
        return sample_rate, audio_data
    
    def get_duration(self, audio_data):
        """Calcule la durée d'un signal audio en secondes."""
        num_samples = len(audio_data)
        duration = num_samples / self.sample_rate
        return duration
    
    def validate_audio(self, audio_data):
        """Valide que l'audio est dans les bonnes limites."""
        if audio_data.dtype not in [np.float32, np.float64, np.int16]:
            raise ValueError(f"Type non supporté : {audio_data.dtype}")
        
        if audio_data.dtype in [np.float32, np.float64]:
            if np.max(np.abs(audio_data)) > 1.0 + 0.01:  # Petite marge
                print(f"⚠ Attention : Audio dépasse [-1, 1], normalisation effectuée")
        
        return True


# Exemple d'utilisation (à tester plus tard)
if __name__ == "__main__":
    # Créer un signal de test simple (1kHz sine wave)
    player = AudioPlayer()
    
    duration = 2.0
    num_samples = int(SAMPLE_RATE * duration)
    t = np.linspace(0, duration, num_samples, endpoint=False)
    
    # Générer une sinusoïde 1kHz
    frequency = 1000
    audio_test = 0.5 * np.sin(2 * np.pi * frequency * t).astype(np.float32)
    
    # Sauvegarder
    player.save_wav("test_1khz.wav", audio_test)
    
    print(f"Durée : {player.get_duration(audio_test):.2f}s")