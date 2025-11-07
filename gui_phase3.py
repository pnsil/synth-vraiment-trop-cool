# ============================================================================
# Audio Synthesizer - Phase 3 GUI
# Interface graphique avec PyQt6 et Matplotlib
# ============================================================================
import sys
import numpy as np
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QSpinBox, QDoubleSpinBox, QListWidget, 
    QListWidgetItem, QGroupBox, QSlider, QComboBox, QFileDialog,
    QMessageBox, QProgressBar, QTabWidget
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QIcon
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure

from synthesis_phase2 import SoundGenerator, MusicalNotes
from audio import AudioPlayer
from config import *
import os


class AudioGeneratorWorker(QThread):
    """Thread worker pour générer l'audio sans bloquer la GUI"""
    
    progress = pyqtSignal(str)
    finished = pyqtSignal(np.ndarray, str)
    error = pyqtSignal(str)
    
    def __init__(self, generator, filename):
        super().__init__()
        self.generator = generator
        self.filename = filename
    
    def run(self):
        try:
            self.progress.emit("Génération du signal audio...")
            audio = self.generator.generate_audio()
            
            self.progress.emit("Sauvegarde du fichier WAV...")
            player = AudioPlayer()
            filepath = player.save_wav(self.filename, audio)
            
            self.finished.emit(audio, filepath)
        except Exception as e:
            self.error.emit(f"Erreur : {str(e)}")


class WaveformCanvas(FigureCanvas):
    """Canvas Matplotlib pour afficher la forme d'onde"""
    
    def __init__(self, parent=None, width=10, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        self.setParent(parent)
    
    def plot_waveform(self, x, y, title="Forme d'onde"):
        """Plot la forme d'onde"""
        self.axes.clear()
        self.axes.plot(x, y, linewidth=1.5, color='#1f77b4')
        self.axes.set_xlabel("Temps (secondes)")
        self.axes.set_ylabel("Amplitude")
        self.axes.set_title(title)
        self.axes.grid(True, alpha=0.3)
        self.axes.set_ylim(-1.1, 1.1)
        self.draw()
    
    def clear_plot(self):
        """Efface le plot"""
        self.axes.clear()
        self.draw()


class AudioSynthesizerGUI(QMainWindow):
    """Interface graphique principale pour le synthétiseur audio"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Audio Synthesizer - Phase 3")
        self.setGeometry(100, 100, 1400, 900)
        
        self.generator = SoundGenerator(duration=DEFAULT_DURATION)
        self.player = AudioPlayer()
        self.worker_thread = None
        self.current_audio = None
        
        self.init_ui()
    
    def init_ui(self):
        """Initialise l'interface utilisateur"""
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal horizontal
        main_layout = QHBoxLayout(central_widget)
        
        # ===== PANEL GAUCHE : Contrôles =====
        left_layout = QVBoxLayout()
        
        # Groupe : Paramètres de synthèse
        params_group = QGroupBox("Paramètres de synthèse")
        params_layout = QVBoxLayout()
        
        # Durée
        duration_layout = QHBoxLayout()
        duration_layout.addWidget(QLabel("Durée (s):"))
        self.duration_spin = QDoubleSpinBox()
        self.duration_spin.setRange(0.1, 60.0)
        self.duration_spin.setValue(DEFAULT_DURATION)
        self.duration_spin.setSingleStep(0.5)
        self.duration_spin.valueChanged.connect(self.on_duration_changed)
        duration_layout.addWidget(self.duration_spin)
        params_layout.addLayout(duration_layout)
        
        # Fréquence d'échantillonnage (affichage seulement)
        sr_layout = QHBoxLayout()
        sr_layout.addWidget(QLabel(f"Sample Rate: {SAMPLE_RATE} Hz"))
        sr_layout.addStretch()
        params_layout.addLayout(sr_layout)
        
        params_group.setLayout(params_layout)
        left_layout.addWidget(params_group)
        
        # Groupe : Ajouter une fonction
        functions_group = QGroupBox("Ajouter une fonction")
        functions_layout = QVBoxLayout()
        
        # Expression input
        expr_layout = QHBoxLayout()
        expr_layout.addWidget(QLabel("Expression:"))
        self.expr_input = QLineEdit()
        self.expr_input.setPlaceholderText("sin(2*pi*440*x)")
        self.expr_input.returnPressed.connect(self.add_function)
        expr_layout.addWidget(self.expr_input)
        functions_layout.addLayout(expr_layout)
        
        # Amplitude slider
        amp_layout = QHBoxLayout()
        amp_layout.addWidget(QLabel("Amplitude:"))
        self.amp_slider = QSlider(Qt.Orientation.Horizontal)
        self.amp_slider.setRange(0, 100)
        self.amp_slider.setValue(80)
        self.amp_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.amp_label = QLabel("0.80")
        self.amp_slider.valueChanged.connect(self.update_amplitude_label)
        amp_layout.addWidget(self.amp_slider)
        amp_layout.addWidget(self.amp_label)
        functions_layout.addLayout(amp_layout)
        
        # Bouton Ajouter
        self.add_btn = QPushButton("+ Ajouter fonction")
        self.add_btn.clicked.connect(self.add_function)
        functions_layout.addWidget(self.add_btn)
        
        functions_group.setLayout(functions_layout)
        left_layout.addWidget(functions_group)
        
        # Groupe : Liste des fonctions
        list_group = QGroupBox("Fonctions actives")
        list_layout = QVBoxLayout()
        
        self.function_list = QListWidget()
        self.function_list.setMaximumHeight(200)
        list_layout.addWidget(self.function_list)
        
        # Bouton Supprimer
        self.remove_btn = QPushButton("- Supprimer sélectionnée")
        self.remove_btn.clicked.connect(self.remove_function)
        list_layout.addWidget(self.remove_btn)
        
        # Bouton Effacer tout
        self.clear_btn = QPushButton("× Effacer tout")
        self.clear_btn.clicked.connect(self.clear_functions)
        list_layout.addWidget(self.clear_btn)
        
        list_group.setLayout(list_layout)
        left_layout.addWidget(list_group)
        
        # Groupe : Contrôles audio
        audio_group = QGroupBox("Contrôles audio")
        audio_layout = QVBoxLayout()
        
        # Bouton Générer
        self.generate_btn = QPushButton("▶ Générer")
        self.generate_btn.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")
        self.generate_btn.clicked.connect(self.generate_audio)
        audio_layout.addWidget(self.generate_btn)
        
        # Bouton Jouer
        self.play_btn = QPushButton("🔊 Jouer")
        self.play_btn.setEnabled(False)
        audio_layout.addWidget(self.play_btn)
        
        # Bouton Sauvegarder
        self.save_btn = QPushButton("💾 Sauvegarder")
        self.save_btn.setEnabled(False)
        self.save_btn.clicked.connect(self.save_audio)
        audio_layout.addWidget(self.save_btn)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        audio_layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Prêt")
        audio_layout.addWidget(self.status_label)
        
        audio_group.setLayout(audio_layout)
        left_layout.addWidget(audio_group)
        
        # Preset rapides
        presets_group = QGroupBox("Presets musicaux")
        presets_layout = QVBoxLayout()
        
        preset_buttons = [
            ("La4 (440Hz)", lambda: self.load_preset_la4()),
            ("Do Majeur", lambda: self.load_preset_do_major()),
            ("Sweep", lambda: self.load_preset_sweep()),
        ]
        
        for name, callback in preset_buttons:
            btn = QPushButton(name)
            btn.clicked.connect(callback)
            presets_layout.addWidget(btn)
        
        presets_group.setLayout(presets_layout)
        left_layout.addWidget(presets_group)
        
        left_layout.addStretch()
        
        # ===== PANEL DROIT : Visualisation =====
        right_layout = QVBoxLayout()
        
        # Canvas Matplotlib
        self.canvas = WaveformCanvas(self, width=8, height=6)
        self.canvas.clear_plot()
        
        toolbar = NavigationToolbar(self.canvas, self)
        right_layout.addWidget(toolbar)
        right_layout.addWidget(self.canvas)
        
        # Layout final
        main_layout.addLayout(left_layout, 30)
        main_layout.addLayout(right_layout, 70)
        
        self.show()
    
    def update_amplitude_label(self, value):
        """Met à jour le label d'amplitude"""
        amp = value / 100.0
        self.amp_label.setText(f"{amp:.2f}")
    
    def on_duration_changed(self):
        """Appelé quand la durée change"""
        self.generator.duration = self.duration_spin.value()
        self.generator.num_samples = int(
            self.generator.sample_rate * self.generator.duration
        )
        self.update_preview()
    
    def add_function(self):
        """Ajoute une fonction à la liste"""
        expr = self.expr_input.text().strip()
        if not expr:
            QMessageBox.warning(self, "Erreur", "Entrez une expression")
            return
        
        try:
            amp = self.amp_slider.value() / 100.0
            self.generator.add_function(expr, amplitude=amp)
            
            # Ajouter à la liste
            item_text = f"{amp:.2f} * ({expr})"
            self.function_list.addItem(item_text)
            
            # Vider l'input
            self.expr_input.clear()
            
            # Mettre à jour la prévisualisation
            self.update_preview()
            
            self.status_label.setText(f"Fonction ajoutée : {expr}")
        
        except ValueError as e:
            QMessageBox.critical(self, "Erreur d'expression", str(e))
    
    def remove_function(self):
        """Supprime la fonction sélectionnée"""
        current_row = self.function_list.currentRow()
        if current_row >= 0:
            self.function_list.takeItem(current_row)
            self.generator.remove_function(current_row)
            self.update_preview()
    
    def clear_functions(self):
        """Efface toutes les fonctions"""
        reply = QMessageBox.question(
            self, "Confirmation",
            "Effacer toutes les fonctions ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.function_list.clear()
            self.generator.clear_functions()
            self.canvas.clear_plot()
            self.status_label.setText("Toutes les fonctions effacées")
    
    def update_preview(self):
        """Met à jour la prévisualisation"""
        try:
            x, y = self.generator.get_waveform_preview(1000)
            if len(x) > 0:
                self.canvas.plot_waveform(x, y, f"Prévisualisation ({len(self.generator.functions)} fonction(s))")
        except Exception as e:
            self.status_label.setText(f"Erreur prévisualisation : {str(e)[:50]}")
    
    def generate_audio(self):
        """Génère l'audio"""
        if not self.generator.functions:
            QMessageBox.warning(self, "Erreur", "Ajoutez au moins une fonction")
            return
        
        self.generate_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        # Créer et lancer le thread worker
        self.worker_thread = AudioGeneratorWorker(
            self.generator, 
            "synthesized_audio.wav"
        )
        self.worker_thread.progress.connect(self.on_progress)
        self.worker_thread.finished.connect(self.on_generation_finished)
        self.worker_thread.error.connect(self.on_generation_error)
        self.worker_thread.start()
    
    def on_progress(self, message):
        """Met à jour le statut"""
        self.status_label.setText(message)
        self.progress_bar.setValue(50)
    
    def on_generation_finished(self, audio, filepath):
        """Appelé quand la génération est finie"""
        self.current_audio = audio
        self.generate_btn.setEnabled(True)
        self.play_btn.setEnabled(True)
        self.save_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        self.status_label.setText(f"✓ Audio généré : {filepath}")
        QMessageBox.information(self, "Succès", f"Audio généré avec succès !\n{filepath}")
    
    def on_generation_error(self, error_msg):
        """Appelé si une erreur se produit"""
        self.generate_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("✗ Erreur de génération")
        QMessageBox.critical(self, "Erreur", error_msg)
    
    def save_audio(self):
        """Sauvegarde l'audio"""
        if self.current_audio is None:
            QMessageBox.warning(self, "Erreur", "Générez d'abord un audio")
            return
        
        filename, _ = QFileDialog.getSaveFileName(
            self, "Sauvegarder le fichier audio",
            "", "Fichiers WAV (*.wav)"
        )
        
        if filename:
            try:
                self.player.save_wav(filename, self.current_audio)
                QMessageBox.information(self, "Succès", f"Fichier sauvegardé :\n{filename}")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Erreur de sauvegarde : {str(e)}")
    
    def load_preset_la4(self):
        """Charge le preset La4"""
        self.generator.clear_functions()
        self.function_list.clear()
        
        self.duration_spin.setValue(2.0)
        
        self.generator.add_function("sin(2*pi*440*x)", amplitude=0.8)
        self.function_list.addItem("0.80 * (sin(2*pi*440*x))")
        
        self.update_preview()
        self.status_label.setText("Preset La4 (440 Hz) chargé")
    
    def load_preset_do_major(self):
        """Charge le preset Do Majeur"""
        self.generator.clear_functions()
        self.function_list.clear()
        
        self.duration_spin.setValue(2.0)
        
        self.generator.add_function(f"sin(2*pi*{MusicalNotes.C4}*x)", amplitude=0.3)
        self.generator.add_function(f"sin(2*pi*{MusicalNotes.E4}*x)", amplitude=0.3)
        self.generator.add_function(f"sin(2*pi*{MusicalNotes.G4}*x)", amplitude=0.3)
        
        self.function_list.addItem(f"0.30 * (sin(2*pi*{MusicalNotes.C4}*x))")
        self.function_list.addItem(f"0.30 * (sin(2*pi*{MusicalNotes.E4}*x))")
        self.function_list.addItem(f"0.30 * (sin(2*pi*{MusicalNotes.G4}*x))")
        
        self.update_preview()
        self.status_label.setText("Preset Do Majeur chargé")
    
    def load_preset_sweep(self):
        """Charge le preset Sweep"""
        self.generator.clear_functions()
        self.function_list.clear()
        
        self.duration_spin.setValue(3.0)
        
        self.generator.add_function("sin(2*pi*(100+200*x)*x)", amplitude=0.7)
        self.function_list.addItem("0.70 * (sin(2*pi*(100+200*x)*x))")
        
        self.update_preview()
        self.status_label.setText("Preset Sweep (100-300 Hz) chargé")


def main():
    app = __import__('PyQt6.QtWidgets', fromlist=['QApplication']).QApplication(sys.argv)
    gui = AudioSynthesizerGUI()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
