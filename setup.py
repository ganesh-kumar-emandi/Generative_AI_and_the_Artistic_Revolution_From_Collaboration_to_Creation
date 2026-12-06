#!/usr/bin/env python3
"""
Setup script for AI Creative Suite
This script helps install all dependencies properly
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed!")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🚀 AI Creative Suite Setup")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        return False
    
    print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro} detected")
    
    # Upgrade pip
    if not run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip"):
        print("⚠️  Continuing anyway...")
    
    # Install NumPy first to avoid conflicts
    if not run_command(f"{sys.executable} -m pip install numpy==1.24.3", "Installing NumPy"):
        return False
    
    # Install PyTorch CPU version
    if not run_command(
        f"{sys.executable} -m pip install torch==2.0.1+cpu torchvision==0.15.2+cpu torchaudio==2.0.2+cpu --index-url https://download.pytorch.org/whl/cpu",
        "Installing PyTorch CPU"
    ):
        return False
    
    # Install other dependencies
    dependencies = [
        "streamlit==1.28.0",
        "diffusers==0.21.4",
        "transformers==4.30.2",
        "accelerate==0.20.3",
        "safetensors==0.3.1",
        "huggingface_hub==0.16.4",
        "tokenizers==0.13.3",
        "librosa==0.10.0",
        "soundfile==0.12.1",
        "plotly==5.15.0",
        "matplotlib==3.7.1",
        "pillow==9.5.0",
        "scipy==1.10.1"
    ]
    
    for dep in dependencies:
        if not run_command(f"{sys.executable} -m pip install {dep}", f"Installing {dep.split('==')[0]}"):
            print(f"⚠️  Failed to install {dep}, continuing...")
    
    print("\n🎉 Setup completed!")
    print("\n📋 Next steps:")
    print("1. Run: streamlit run launcher.py")
    print("2. Or run individual apps:")
    print("   - streamlit run app.py (Text-to-Image)")
    print("   - streamlit run app_text.py (Writing)")
    print("   - streamlit run app_music.py (Music)")
    print("   - streamlit run app_eval.py (3D Visuals)")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ Setup failed. Please check the errors above.")
        sys.exit(1)
    else:
        print("\n✅ Setup completed successfully!")
