#!/usr/bin/env python3
"""
AI Creative Suite Launcher
A simple launcher for all the AI creative applications
"""

import streamlit as st
import subprocess
import sys
import os
from pathlib import Path

# Set page configuration
st.set_page_config(
    page_title="🚀 AI Creative Suite Launcher",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #1f77b4, #ff7f0e, #2ca02c, #d62728);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .app-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 1rem;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease;
    }
    .app-card:hover {
        transform: translateY(-5px);
    }
    .feature-list {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<h1 class="main-header">🚀 AI Creative Suite Launcher</h1>', unsafe_allow_html=True)
st.markdown("### Choose your creative AI application and start creating amazing content!")

# Sidebar with system info
with st.sidebar:
    st.header("ℹ️ System Information")
    
    # Check Python version
    python_version = sys.version.split()[0]
    st.metric("Python Version", python_version)
    
    # Check if required packages are installed
    st.subheader("📦 Package Status")
    
    required_packages = [
        "streamlit", "torch", "transformers", "diffusers", 
        "plotly", "matplotlib", "numpy", "pillow"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            st.success(f"✅ {package}")
        except ImportError:
            st.error(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        st.warning("Some packages are missing. Run: `pip install -r requirements.txt`")
    
    # Performance tips
    st.subheader("⚡ Performance Tips")
    st.info("""
    - Close other applications for better performance
    - Use SSD storage for faster model loading
    - Monitor CPU usage in Task Manager
    - Start with smaller models for faster generation
    """)

# Main content
col1, col2 = st.columns(2)

with col1:
    # Text-to-Image Generator
    with st.container():
        st.markdown("""
        <div class="app-card">
            <h2>🎨 Text-to-Image Generator</h2>
            <p>Generate stunning images from text descriptions using Stable Diffusion</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Launch Text-to-Image", use_container_width=True, type="primary"):
            try:
                subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app.py"])
                st.success("✅ Text-to-Image app launched!")
            except Exception as e:
                st.error(f"❌ Error launching app: {str(e)}")
        
        with st.expander("📋 Features"):
            st.markdown("""
            - **Fast CPU Processing**: Optimized Stable Diffusion models
            - **Multiple Models**: SD 1.4 and 1.5 support
            - **Advanced Controls**: Customizable parameters
            - **Quality Options**: Balance speed vs quality
            - **Download Support**: Save generated images
            """)
    
    # Creative Writing Generator
    with st.container():
        st.markdown("""
        <div class="app-card">
            <h2>✍️ Creative Writing Generator</h2>
            <p>Generate stories, poems, and creative content with AI</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Launch Writing Generator", use_container_width=True, type="primary"):
            try:
                subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app_text.py"])
                st.success("✅ Writing Generator app launched!")
            except Exception as e:
                st.error(f"❌ Error launching app: {str(e)}")
        
        with st.expander("📋 Features"):
            st.markdown("""
            - **Multiple Genres**: Stories, poems, dialogues
            - **Optimized Models**: Fast CPU models
            - **Advanced Parameters**: Temperature, top-p, etc.
            - **Quick Templates**: Pre-built prompts
            - **Export Options**: Download generated text
            """)

with col2:
    # Text-to-Music Generator
    with st.container():
        st.markdown("""
        <div class="app-card">
            <h2>🎵 Text-to-Music Generator</h2>
            <p>Create music from text descriptions using MusicGen</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Launch Music Generator", use_container_width=True, type="primary"):
            try:
                subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app_music.py"])
                st.success("✅ Music Generator app launched!")
            except Exception as e:
                st.error(f"❌ Error launching app: {str(e)}")
        
        with st.expander("📋 Features"):
            st.markdown("""
            - **MusicGen Integration**: High-quality music generation
            - **Fallback System**: Alternative generation available
            - **Multiple Genres**: Classical, jazz, electronic, etc.
            - **Audio Visualization**: Waveform display
            - **Download Support**: Save generated audio
            """)
    
    # 3D Visuals Generator
    with st.container():
        st.markdown("""
        <div class="app-card">
            <h2>🎨 3D Visuals Generator</h2>
            <p>Create stunning 3D visualizations from text descriptions</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Launch 3D Visuals", use_container_width=True, type="primary"):
            try:
                subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app_eval.py"])
                st.success("✅ 3D Visuals app launched!")
            except Exception as e:
                st.error(f"❌ Error launching app: {str(e)}")
        
        with st.expander("📋 Features"):
            st.markdown("""
            - **Multiple 3D Types**: Surface, scatter, bar, line plots
            - **Interactive Visualizations**: Plotly-powered graphics
            - **Color Schemes**: Various color palettes
            - **Animation Support**: Animated 3D visualizations
            - **Export Options**: Download static images
            """)

# Quick start guide
st.markdown("---")
st.markdown("## 🚀 Quick Start Guide")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="feature-list">
        <h3>📋 Prerequisites</h3>
        <ul>
            <li>Python 3.8 or higher</li>
            <li>Windows 10/11</li>
            <li>8GB RAM minimum (16GB recommended)</li>
            <li>4+ core CPU recommended</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-list">
        <h3>⚡ Performance Tips</h3>
        <ul>
            <li>Close other applications</li>
            <li>Use smaller models for speed</li>
            <li>Monitor CPU usage</li>
            <li>Use SSD storage</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Installation instructions
with st.expander("🔧 Installation Instructions"):
    st.markdown("""
    ### Step 1: Install Dependencies
    ```bash
    pip install -r requirements.txt
    ```
    
    ### Step 2: Launch Applications
    - Use the buttons above to launch any application
    - Or run directly from command line:
    ```bash
    streamlit run app.py              # Text-to-Image
    streamlit run app_text.py         # Writing Generator
    streamlit run app_music.py        # Music Generator
    streamlit run app_eval.py         # 3D Visuals
    ```
    
    ### Step 3: Start Creating!
    - Enter descriptive prompts
    - Adjust settings for speed vs quality
    - Download your generated content
    """)

# Troubleshooting
with st.expander("🔧 Troubleshooting"):
    st.markdown("""
    ### Common Issues:
    
    **Out of Memory:**
    - Close other applications
    - Reduce resolution/steps
    - Restart the application
    
    **Slow Generation:**
    - Use smaller models
    - Reduce parameters
    - Check CPU usage
    
    **Model Loading Errors:**
    - Check internet connection
    - Clear cache: `streamlit cache clear`
    - Reinstall dependencies
    
    **Audio Issues:**
    - Install soundfile: `pip install soundfile`
    - Check audio drivers
    - Try alternative mode
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; margin-top: 2rem;'>
    <p>🚀 AI Creative Suite - Optimized for CPU • Built with Streamlit</p>
    <p>Happy Creating! 🎨✨</p>
</div>
""", unsafe_allow_html=True)
