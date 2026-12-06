# 🚀 Installation Guide - AI Creative Suite

## Quick Fix for Your Issues

The errors you're seeing are due to:
1. **NumPy 2.x compatibility issues** with older PyTorch versions
2. **Package version conflicts** between different libraries
3. **Missing dependencies** for some packages

## 🔧 Step-by-Step Solution

### Option 1: Use the Setup Script (Recommended)

1. **Run the setup script:**
   ```bash
   python setup.py
   ```

2. **Launch the simple launcher:**
   ```bash
   streamlit run launcher_simple.py
   ```

### Option 2: Manual Installation

1. **First, uninstall problematic packages:**
   ```bash
   pip uninstall numpy torch torchvision torchaudio transformers diffusers accelerate safetensors
   ```

2. **Install NumPy first (to avoid conflicts):**
   ```bash
   pip install numpy==1.24.3
   ```

3. **Install PyTorch CPU version:**
   ```bash
   pip install torch==2.0.1+cpu torchvision==0.15.2+cpu torchaudio==2.0.2+cpu --index-url https://download.pytorch.org/whl/cpu
   ```

4. **Install other dependencies:**
   ```bash
   pip install streamlit==1.28.0
   pip install diffusers==0.21.4
   pip install transformers==4.30.2
   pip install accelerate==0.20.3
   pip install safetensors==0.3.1
   pip install huggingface_hub==0.16.4
   pip install tokenizers==0.13.3
   pip install librosa==0.10.0
   pip install soundfile==0.12.1
   pip install plotly==5.15.0
   pip install matplotlib==3.7.1
   pip install pillow==9.5.0
   pip install scipy==1.10.1
   ```

5. **Launch the simple launcher:**
   ```bash
   streamlit run launcher_simple.py
   ```

## 🎯 What Each App Does

### 🎨 Text-to-Image (`app.py`)
- Generate images from text descriptions
- Uses Stable Diffusion models
- Optimized for CPU processing

### ✍️ Creative Writing (`app_text.py`)
- Generate stories, poems, and creative content
- Uses GPT-2, DialoGPT, and GPT-Neo models
- Multiple writing styles and genres

### 🎵 Text-to-Music (`app_music.py`)
- Generate music from text descriptions
- Uses MusicGen or fallback synthesis
- Multiple genres and styles

### 🎨 3D Visuals (`app_eval.py`)
- Create 3D visualizations from text
- Interactive 3D plots and charts
- Multiple visualization types

## ⚡ Performance Tips

### For Faster Generation:
- Use smaller models (GPT-2 instead of GPT-Neo)
- Reduce inference steps (20-30 for images)
- Use lower resolution settings
- Close other applications

### For Better Quality:
- Use larger models when available
- Increase inference steps (40-50 for images)
- Use higher resolution settings
- Be more descriptive in prompts

## 🔧 Troubleshooting

### If you still get errors:

1. **Clear pip cache:**
   ```bash
   pip cache purge
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv ai_creative_env
   ai_creative_env\Scripts\activate  # Windows
   ```

3. **Upgrade pip:**
   ```bash
   python -m pip install --upgrade pip
   ```

4. **Try the setup script again:**
   ```bash
   python setup.py
   ```

### Common Issues:

**"No matching distribution found":**
- Try installing packages one by one
- Check your Python version (3.8+ required)
- Use the setup script

**NumPy compatibility warnings:**
- This is fixed by using NumPy 1.24.3
- The setup script handles this automatically

**Memory errors:**
- Close other applications
- Reduce model size or resolution
- Restart your computer

## 🚀 Quick Start

Once installed, you can:

1. **Use the launcher:**
   ```bash
   streamlit run launcher_simple.py
   ```

2. **Or run apps directly:**
   ```bash
   streamlit run app.py              # Text-to-Image
   streamlit run app_text.py         # Writing
   streamlit run app_music.py        # Music
   streamlit run app_eval.py         # 3D Visuals
   ```

3. **Start creating:**
   - Enter descriptive prompts
   - Adjust settings for speed vs quality
   - Download your generated content

## 📞 Need Help?

If you're still having issues:

1. Check that Python 3.8+ is installed
2. Make sure you have at least 8GB RAM
3. Try the setup script first
4. Install packages one by one if needed
5. Use the simple launcher to avoid import issues

---

**Happy Creating! 🎨✨**
