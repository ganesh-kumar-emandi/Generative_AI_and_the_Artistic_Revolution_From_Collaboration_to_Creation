#!/usr/bin/env python3
"""
Test script to verify AI Creative Suite installation
"""

import sys
import importlib

def test_import(module_name, description):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {description} - OK")
        return True
    except ImportError as e:
        print(f"❌ {description} - FAILED: {str(e)}")
        return False

def main():
    print("🧪 Testing AI Creative Suite Installation")
    print("=" * 50)
    
    # Test basic packages
    basic_packages = [
        ("streamlit", "Streamlit"),
        ("numpy", "NumPy"),
        ("torch", "PyTorch"),
        ("torchvision", "TorchVision"),
        ("torchaudio", "TorchAudio"),
    ]
    
    print("\n📦 Testing Basic Packages:")
    basic_success = 0
    for module, desc in basic_packages:
        if test_import(module, desc):
            basic_success += 1
    
    # Test ML packages
    ml_packages = [
        ("transformers", "Transformers"),
        ("diffusers", "Diffusers"),
        ("accelerate", "Accelerate"),
        ("safetensors", "SafeTensors"),
        ("huggingface_hub", "HuggingFace Hub"),
    ]
    
    print("\n🤖 Testing ML Packages:")
    ml_success = 0
    for module, desc in ml_packages:
        if test_import(module, desc):
            ml_success += 1
    
    # Test visualization packages
    viz_packages = [
        ("plotly", "Plotly"),
        ("matplotlib", "Matplotlib"),
        ("pillow", "Pillow"),
    ]
    
    print("\n📊 Testing Visualization Packages:")
    viz_success = 0
    for module, desc in viz_packages:
        if test_import(module, desc):
            viz_success += 1
    
    # Test audio packages
    audio_packages = [
        ("librosa", "Librosa"),
        ("soundfile", "SoundFile"),
    ]
    
    print("\n🎵 Testing Audio Packages:")
    audio_success = 0
    for module, desc in audio_packages:
        if test_import(module, desc):
            audio_success += 1
    
    # Test audiocraft (optional)
    print("\n🎼 Testing Audio Generation:")
    if test_import("audiocraft", "Audiocraft"):
        print("   - MusicGen will be available")
        audio_success += 1
    else:
        print("   - Using alternative music generation")
    
    # Summary
    print("\n" + "=" * 50)
    print("📋 Installation Summary:")
    print(f"   Basic Packages: {basic_success}/{len(basic_packages)}")
    print(f"   ML Packages: {ml_success}/{len(ml_packages)}")
    print(f"   Visualization: {viz_success}/{len(viz_packages)}")
    print(f"   Audio: {audio_success}/{len(audio_packages) + 1}")
    
    total_packages = len(basic_packages) + len(ml_packages) + len(viz_packages) + len(audio_packages) + 1
    total_success = basic_success + ml_success + viz_success + audio_success
    
    print(f"\n🎯 Overall: {total_success}/{total_packages} packages installed")
    
    if total_success >= total_packages * 0.8:  # 80% success rate
        print("✅ Installation looks good! You can run the applications.")
        print("\n🚀 Next steps:")
        print("   streamlit run launcher_simple.py")
    else:
        print("❌ Some packages are missing. Please run:")
        print("   python setup.py")
    
    return total_success >= total_packages * 0.8

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
