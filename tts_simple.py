import pyttsx3
import numpy as np
import tempfile
import soundfile as sf
import os

class TextToSpeechService:
    def __init__(self, device=None):
        """Simple TTS using Windows built-in speech synthesis"""
        self.engine = pyttsx3.init()
        self.sample_rate = 22050
        
        # Set voice properties
        voices = self.engine.getProperty('voices')
        if voices:
            self.engine.setProperty('voice', voices[0].id)
        
        self.engine.setProperty('rate', 150)  # Speed
        self.engine.setProperty('volume', 0.9)  # Volume
    
    def synthesize(self, text, audio_prompt_path=None, exaggeration=0.5, cfg_weight=0.5):
        """Synthesize text to speech"""
        # Create temporary file
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            # Save to temporary file
            self.engine.save_to_file(text, temp_path)
            self.engine.runAndWait()
            
            # Load audio data
            audio_data, sr = sf.read(temp_path)
            
            # Convert to numpy array
            if len(audio_data.shape) > 1:
                audio_data = audio_data[:, 0]  # Take first channel if stereo
            
            return sr, audio_data.astype(np.float32)
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    def long_form_synthesize(self, text, audio_prompt_path=None, exaggeration=0.5, cfg_weight=0.5):
        """Synthesize long text"""
        return self.synthesize(text, audio_prompt_path, exaggeration, cfg_weight)
    
    def save_voice_sample(self, text, output_path, audio_prompt_path=None):
        """Save voice sample to file"""
        self.engine.save_to_file(text, output_path)
        self.engine.runAndWait()