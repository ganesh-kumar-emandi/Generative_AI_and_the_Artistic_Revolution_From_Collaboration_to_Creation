# musicgen_app.py

import streamlit as st
import torch
import torchaudio
import numpy as np
import time
import gc
import os
from pathlib import Path

# Set page configuration - must be first
st.set_page_config(
    page_title="🎵 Text-to-Music Generator (CPU Optimized)", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Try to import audiocraft, fallback to alternative if not available
try:
    from audiocraft.models import MusicGen
    from audiocraft.data.audio import audio_write
    AUDIOCRAFT_AVAILABLE = True
except ImportError:
    AUDIOCRAFT_AVAILABLE = False
    st.warning("⚠️ Audiocraft not available. Using alternative music generation.")

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #8a2be2;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #f0f8ff;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #8a2be2;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
    }
    .music-box {
        background-color: #fff0f5;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #ff69b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🎵 Text-to-Music Generator (CPU Optimized)</h1>', unsafe_allow_html=True)
st.markdown("### Generate music from text descriptions! Optimized for speed and quality.")

# Sidebar for advanced options
with st.sidebar:
    st.header("⚙️ Generation Settings")
    
    # Model selection
    if AUDIOCRAFT_AVAILABLE:
        model_choice = st.selectbox(
            "Select Model",
            [
                "facebook/musicgen-small",  # Fast and efficient
                "facebook/musicgen-medium",  # Better quality
                "facebook/musicgen-large",  # Best quality (slower)
            ],
            help="Choose the model for generation"
        )
    else:
        st.info("Using alternative music generation")
        model_choice = "alternative"
    
    # Music parameters
    duration = st.slider(
        "Duration (seconds)", 
        min_value=5, 
        max_value=30, 
        value=10,
        help="Length of generated music"
    )
    
    # Genre selection
    genre = st.selectbox(
        "Music Genre",
        [
            "Any", "Classical", "Jazz", "Rock", "Pop", "Electronic", 
            "Folk", "Blues", "Country", "Hip Hop", "Ambient", "Lofi"
        ],
        help="Select a music genre"
    )
    
    # Tempo selection
    tempo = st.selectbox(
        "Tempo",
        ["Any", "Slow", "Medium", "Fast"],
        help="Select the tempo of the music"
    )
    
    # Advanced options
    with st.expander("Advanced Options"):
        sample_rate = st.selectbox(
            "Sample Rate",
            [22050, 44100],
            index=0,
            help="Higher sample rate = better quality but slower"
        )
        
        use_melody = st.checkbox(
            "Use Melody Conditioning", 
            value=False,
            help="Generate music with melody (slower but more musical)"
        )

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    # Enhanced prompt input with suggestions
    default_prompt = "lofi chill beats with piano and soft drums"
    
    prompt = st.text_area(
        "Enter your music description", 
        default_prompt,
        height=100,
        help="Describe the music you want to generate"
    )
    
    # Example prompts
    with st.expander("💡 Example Prompts"):
        st.write("""
        **Popular Styles:**
        - "lofi chill beats with piano and soft drums"
        - "epic orchestral music with dramatic strings"
        - "jazz piano trio with smooth saxophone"
        - "electronic dance music with heavy bass"
        - "peaceful ambient music with nature sounds"
        
        **Detailed Descriptions:**
        - "A melancholic piano piece with gentle rain sounds in the background"
        - "Upbeat pop song with electric guitar and synthesizers"
        - "Classical symphony with full orchestra and choir"
        - "Relaxing meditation music with Tibetan singing bowls"
        """)

with col2:
    st.markdown("### 🚀 Quick Actions")
    
    # Generate button
    if st.button("🎵 Generate Music", type="primary", use_container_width=True):
        if prompt.strip():
            generate_music = True
        else:
            st.error("Please enter a prompt!")
            generate_music = False
    else:
        generate_music = False
    
    # Quick generation options
    st.markdown("### ⚡ Quick Generate")
    quick_prompts = {
        "Chill Lofi": "lofi chill beats with piano and soft drums",
        "Epic Orchestral": "epic orchestral music with dramatic strings and brass",
        "Jazz Vibes": "smooth jazz with piano, bass, and saxophone",
        "Electronic": "electronic dance music with synthesizers and heavy bass",
        "Ambient": "peaceful ambient music with nature sounds and pads"
    }
    
    for style, quick_prompt in quick_prompts.items():
        if st.button(f"🎼 {style}", use_container_width=True):
            prompt = quick_prompt
            generate_music = True

# Improved alternative music generation function
def generate_advanced_music(prompt, duration, sample_rate, genre, tempo):
    """Generate more varied music using advanced synthesis"""
    try:
        # Create time array
        t = np.linspace(0, duration, int(sample_rate * duration))
        
        # Analyze prompt for keywords
        prompt_lower = prompt.lower()
        
        # Add randomization based on prompt hash for variety
        import hashlib
        prompt_hash = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        np.random.seed(prompt_hash)
        
        # Determine base characteristics from prompt
        if any(word in prompt_lower for word in ['lofi', 'chill', 'ambient', 'peaceful']):
            base_freq = 220 + np.random.uniform(-20, 20)  # A3 with variation
            tempo_factor = 0.5 + np.random.uniform(-0.1, 0.1)
            complexity = 0.3 + np.random.uniform(-0.1, 0.1)
        elif any(word in prompt_lower for word in ['epic', 'orchestral', 'dramatic']):
            base_freq = 440 + np.random.uniform(-30, 30)  # A4 with variation
            tempo_factor = 1.2 + np.random.uniform(-0.2, 0.2)
            complexity = 0.8 + np.random.uniform(-0.1, 0.1)
        elif any(word in prompt_lower for word in ['jazz', 'smooth', 'saxophone']):
            base_freq = 330 + np.random.uniform(-25, 25)  # E4 with variation
            tempo_factor = 0.8 + np.random.uniform(-0.15, 0.15)
            complexity = 0.7 + np.random.uniform(-0.1, 0.1)
        elif any(word in prompt_lower for word in ['electronic', 'dance', 'bass']):
            base_freq = 110 + np.random.uniform(-15, 15)  # A2 with variation
            tempo_factor = 1.5 + np.random.uniform(-0.2, 0.2)
            complexity = 0.9 + np.random.uniform(-0.1, 0.1)
        elif any(word in prompt_lower for word in ['classical', 'symphony']):
            base_freq = 440 + np.random.uniform(-30, 30)  # A4 with variation
            tempo_factor = 1.0 + np.random.uniform(-0.15, 0.15)
            complexity = 0.8 + np.random.uniform(-0.1, 0.1)
        else:
            base_freq = 330 + np.random.uniform(-25, 25)  # Default with variation
            tempo_factor = 1.0 + np.random.uniform(-0.2, 0.2)
            complexity = 0.5 + np.random.uniform(-0.1, 0.1)
        
        # Apply genre-specific modifications
        if genre == "Classical":
            base_freq = 440 + np.random.uniform(-30, 30)
            tempo_factor *= 0.8 + np.random.uniform(-0.1, 0.1)
            complexity = 0.8 + np.random.uniform(-0.1, 0.1)
        elif genre == "Jazz":
            base_freq = 330 + np.random.uniform(-25, 25)
            tempo_factor *= 0.7 + np.random.uniform(-0.1, 0.1)
            complexity = 0.7 + np.random.uniform(-0.1, 0.1)
        elif genre == "Rock":
            base_freq = 220 + np.random.uniform(-20, 20)
            tempo_factor *= 1.3 + np.random.uniform(-0.2, 0.2)
            complexity = 0.9 + np.random.uniform(-0.1, 0.1)
        elif genre == "Pop":
            base_freq = 440 + np.random.uniform(-30, 30)
            tempo_factor *= 1.1 + np.random.uniform(-0.15, 0.15)
            complexity = 0.6 + np.random.uniform(-0.1, 0.1)
        elif genre == "Electronic":
            base_freq = 110 + np.random.uniform(-15, 15)
            tempo_factor *= 1.4 + np.random.uniform(-0.2, 0.2)
            complexity = 0.9 + np.random.uniform(-0.1, 0.1)
        elif genre == "Ambient":
            base_freq = 220 + np.random.uniform(-20, 20)
            tempo_factor *= 0.4 + np.random.uniform(-0.1, 0.1)
            complexity = 0.3 + np.random.uniform(-0.1, 0.1)
        elif genre == "Lofi":
            base_freq = 220 + np.random.uniform(-20, 20)
            tempo_factor *= 0.6 + np.random.uniform(-0.1, 0.1)
            complexity = 0.4 + np.random.uniform(-0.1, 0.1)
        
        # Apply tempo modifications
        if tempo == "Slow":
            tempo_factor *= 0.5 + np.random.uniform(-0.1, 0.1)
        elif tempo == "Fast":
            tempo_factor *= 1.5 + np.random.uniform(-0.2, 0.2)
        
        # Generate multiple layers with more variation
        signal = np.zeros_like(t)
        
        # Main melody layer with randomized frequencies
        melody_freqs = [
            base_freq * (1 + np.random.uniform(-0.1, 0.1)),
            base_freq * 1.25 * (1 + np.random.uniform(-0.1, 0.1)),
            base_freq * 1.5 * (1 + np.random.uniform(-0.1, 0.1)),
            base_freq * 2 * (1 + np.random.uniform(-0.1, 0.1))
        ]
        melody_amps = [0.4, 0.3, 0.2, 0.1]
        
        for i, (freq, amp) in enumerate(zip(melody_freqs, melody_amps)):
            # Add more variation based on complexity and randomization
            freq_var = freq * (1 + complexity * np.sin(2 * np.pi * (0.1 + np.random.uniform(-0.05, 0.05)) * t))
            phase = np.sin(2 * np.pi * (0.05 + np.random.uniform(-0.02, 0.02)) * t) * complexity
            # Add some randomness to amplitude
            amp_var = amp * (1 + np.random.uniform(-0.2, 0.2))
            signal += amp_var * np.sin(2 * np.pi * freq_var * t * tempo_factor + phase)
        
        # Bass layer with variation
        bass_freq = base_freq * 0.5 * (1 + np.random.uniform(-0.1, 0.1))
        bass_amp = 0.3 * complexity * (1 + np.random.uniform(-0.2, 0.2))
        bass_signal = bass_amp * np.sin(2 * np.pi * bass_freq * t * tempo_factor)
        signal += bass_signal
        
        # Percussion layer (for electronic/rock) with randomization
        if any(word in prompt_lower for word in ['electronic', 'dance', 'rock', 'bass']):
            # Create randomized drum pattern
            kick_freq = 60 + np.random.uniform(-10, 10)
            kick_amp = 0.2 * (1 + np.random.uniform(-0.3, 0.3))
            kick_pattern = np.zeros_like(t)
            
            # Randomize kick timing
            kick_times = np.arange(0, duration, 1/tempo_factor) + np.random.uniform(-0.1, 0.1, len(np.arange(0, duration, 1/tempo_factor)))
            
            for kick_time in kick_times:
                if 0 <= kick_time < duration:
                    idx = int(kick_time * sample_rate)
                    if idx < len(kick_pattern):
                        kick_pattern[idx] = kick_amp * np.exp(-kick_freq * abs(t[idx] - kick_time))
            signal += kick_pattern
        
        # Add harmonic content with variation
        harmonics = [2, 3, 4, 5]
        for harmonic in harmonics:
            harmonic_amp = 0.1 * complexity / harmonic * (1 + np.random.uniform(-0.3, 0.3))
            harmonic_freq = base_freq * harmonic * (1 + np.random.uniform(-0.05, 0.05))
            signal += harmonic_amp * np.sin(2 * np.pi * harmonic_freq * t * tempo_factor)
        
        # Add envelope and fade with variation
        envelope = np.exp(-t / (duration * (2 + np.random.uniform(-0.5, 0.5))))
        signal *= envelope
        
        # Add some noise for texture with randomization
        if complexity > 0.5:
            noise_level = 0.02 * complexity * (1 + np.random.uniform(-0.5, 0.5))
            noise = np.random.normal(0, noise_level, len(signal))
            signal += noise
        
        # Add some frequency modulation for more variety
        if complexity > 0.6:
            fm_freq = base_freq * 0.1 * (1 + np.random.uniform(-0.2, 0.2))
            fm_depth = 0.1 * complexity * (1 + np.random.uniform(-0.3, 0.3))
            fm_signal = fm_depth * np.sin(2 * np.pi * fm_freq * t)
            signal += fm_signal
        
        # Normalize
        signal = signal / np.max(np.abs(signal)) * 0.8
        
        return signal, sample_rate
    except Exception as e:
        st.error(f"Error generating advanced music: {str(e)}")
        return None, None

# Optimized model loading with better caching
@st.cache_resource(show_spinner="Loading AI model (first time only)...")
def load_music_model(model_name):
    """Load and optimize the music generation model for CPU"""
    try:
        if not AUDIOCRAFT_AVAILABLE:
            return "alternative"
        
        # Load the model
        model = MusicGen.get_pretrained(model_name)
        
        # CPU optimizations
        model = model.to('cpu')
        model.eval()
        
        return model
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

# Generation function with progress tracking
def generate_music_with_progress(prompt, model_name, duration, sample_rate, use_melody, genre, tempo):
    """Generate music with progress tracking"""
    start_time = time.time()
    
    # Create progress indicators
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Load model
        status_text.text("Loading AI model...")
        model = load_music_model(model_name)
        
        if model is None:
            return None, None
        
        progress_bar.progress(25)
        status_text.text("Processing prompt...")
        
        if model == "alternative":
            # Use advanced music generation
            progress_bar.progress(50)
            status_text.text("Generating advanced music...")
            
            signal, sr = generate_advanced_music(prompt, duration, sample_rate, genre, tempo)
            
            if signal is not None:
                progress_bar.progress(100)
                status_text.text("Processing complete!")
                
                generation_time = time.time() - start_time
                return signal, sr, generation_time
            else:
                return None, None, 0
        else:
            # Use MusicGen
            progress_bar.progress(50)
            status_text.text("Generating music...")
            
            # Set generation parameters
            model.set_generation_params(
                duration=duration,
                use_sampling=True,
                temperature=1.0,
                top_k=250,
                top_p=0.95
            )
            
            # Generate music
            with torch.no_grad():
                wav = model.generate([prompt], progress=True)
            
            progress_bar.progress(100)
            status_text.text("Processing complete!")
            
            generation_time = time.time() - start_time
            
            # Convert to numpy array
            audio_data = wav[0].cpu().numpy()
            sample_rate = model.sample_rate
            
            return audio_data, sample_rate, generation_time
        
    except Exception as e:
        st.error(f"Generation failed: {str(e)}")
        return None, None, 0
    finally:
        # Clean up memory
        gc.collect()
        torch.cuda.empty_cache() if torch.cuda.is_available() else None

# Main generation logic
if generate_music and prompt.strip():
    st.markdown('<div class="info-box">🚀 Generating your music with optimized CPU settings...</div>', unsafe_allow_html=True)
    
    # Generate music
    result = generate_music_with_progress(
        prompt=prompt,
        model_name=model_choice,
        duration=duration,
        sample_rate=sample_rate,
        use_melody=use_melody,
        genre=genre,
        tempo=tempo
    )
    
    if result and result[0] is not None:
        audio_data, sr, gen_time = result
        
        # Display results
        st.markdown('<div class="success-box">✅ Music generated successfully!</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f'<div class="music-box"><h4>🎵 Your Generated Music</h4><p><strong>Prompt:</strong> {prompt}</p><p><strong>Genre:</strong> {genre} | <strong>Tempo:</strong> {tempo}</p></div>', unsafe_allow_html=True)
            
            # Display audio player
            st.audio(audio_data, sample_rate=sr)
            
            # Audio visualization
            try:
                import matplotlib.pyplot as plt
                
                fig, ax = plt.subplots(figsize=(10, 3))
                time_axis = np.linspace(0, duration, len(audio_data))
                ax.plot(time_axis, audio_data)
                ax.set_xlabel('Time (seconds)')
                ax.set_ylabel('Amplitude')
                ax.set_title('Audio Waveform')
                ax.grid(True, alpha=0.3)
                st.pyplot(fig)
            except ImportError:
                st.info("Install matplotlib for audio visualization")
        
        with col2:
            st.metric("Generation Time", f"{gen_time:.1f}s")
            st.metric("Duration", f"{duration}s")
            st.metric("Sample Rate", f"{sr} Hz")
            st.metric("Model", model_choice.split('/')[-1] if '/' in model_choice else model_choice)
            
            # Download button
            try:
                import soundfile as sf
                import io
                
                # Create audio buffer
                audio_buffer = io.BytesIO()
                sf.write(audio_buffer, audio_data, sr, format='WAV')
                audio_buffer.seek(0)
                
                st.download_button(
                    label="📥 Download Audio",
                    data=audio_buffer.getvalue(),
                    file_name=f"generated_music_{int(time.time())}.wav",
                    mime="audio/wav"
                )
            except ImportError:
                st.info("Install soundfile for audio download")

# Performance tips
with st.expander("💡 Performance Tips"):
    st.write("""
    **For faster generation:**
    - Use smaller models (musicgen-small)
    - Reduce duration (5-10 seconds)
    - Use lower sample rate (22050 Hz)
    - Disable melody conditioning
    
    **For better quality:**
    - Use larger models (musicgen-large)
    - Increase duration (15-30 seconds)
    - Use higher sample rate (44100 Hz)
    - Enable melody conditioning
    - Be specific in your prompts
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    Powered by MusicGen • Optimized for CPU • Built with Streamlit
</div>
""", unsafe_allow_html=True)
