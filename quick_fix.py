#!/usr/bin/env python3
"""
Quick Fix Script for AI Creative Suite Issues
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed!")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🔧 Quick Fix for AI Creative Suite")
    print("=" * 40)
    
    # Step 1: Clear pip cache
    print("\n📦 Step 1: Clearing pip cache...")
    run_command(f"{sys.executable} -m pip cache purge", "Clearing pip cache")
    
    # Step 2: Uninstall problematic packages
    print("\n🗑️ Step 2: Removing problematic packages...")
    packages_to_remove = [
        "numpy", "torch", "torchvision", "torchaudio", 
        "transformers", "diffusers", "accelerate", "safetensors"
    ]
    
    for package in packages_to_remove:
        run_command(f"{sys.executable} -m pip uninstall {package} -y", f"Removing {package}")
    
    # Step 3: Install NumPy first
    print("\n📊 Step 3: Installing NumPy...")
    if not run_command(f"{sys.executable} -m pip install numpy==1.24.3", "Installing NumPy"):
        print("❌ Failed to install NumPy. Please check your internet connection.")
        return False
    
    # Step 4: Install PyTorch CPU
    print("\n🔥 Step 4: Installing PyTorch CPU...")
    pytorch_cmd = f"{sys.executable} -m pip install torch==2.0.1+cpu torchvision==0.15.2+cpu torchaudio==2.0.2+cpu --index-url https://download.pytorch.org/whl/cpu"
    if not run_command(pytorch_cmd, "Installing PyTorch CPU"):
        print("❌ Failed to install PyTorch. Please check your internet connection.")
        return False
    
    # Step 5: Install other dependencies
    print("\n📚 Step 5: Installing other dependencies...")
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
        run_command(f"{sys.executable} -m pip install {dep}", f"Installing {dep.split('==')[0]}")
    
    # Step 6: Test installation
    print("\n🧪 Step 6: Testing installation...")
    if run_command(f"{sys.executable} test_install.py", "Running installation test"):
        print("\n🎉 Quick fix completed successfully!")
        print("\n🚀 You can now run:")
        print("   streamlit run launcher_simple.py")
        return True
    else:
        print("\n❌ Some issues remain. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n💡 If you're still having issues, try:")
        print("   1. Check your internet connection")
        print("   2. Make sure Python 3.8+ is installed")
        print("   3. Try running: python setup.py")
        sys.exit(1)
    else:
        print("\n✅ Quick fix completed! Happy creating! 🎨✨")
