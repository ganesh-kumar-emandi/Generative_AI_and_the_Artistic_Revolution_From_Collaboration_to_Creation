# Generative AI and the Artistic Revolution: From Collaboration to Creation

A CPU-optimized **AI Creative Suite** built with Streamlit, PyTorch, Hugging Face `diffusers` & `transformers`, Plotly/Matplotlib, and the bundled `riffusion` codebase for multimodal creative generation—images, creative writing, music/audio, and interactive 3D visualizations—without requiring a dedicated GPU.

---

## Features & Applications

| Application | File | Description |
| :--- | :--- | :--- |
| **Suite Launcher** | `launcher_simple.py` / `launcher.py` | Unified Streamlit dashboard to launch and navigate all creative apps. |
| **Text-to-Image (CPU)** | `app.py` / `app_simple.py` | Generates images from text prompts using `CompVis/stable-diffusion-v1-4` on CPU with attention slicing, configurable steps, guidance scale, seed, negative prompt, and output sizes (`512x512`, `512x768`, `768x512`). |
| **Creative Writing (CPU)** | `app_text.py` | Generates stories, poems, creative writing, and dialogues using `microsoft/DialoGPT-medium`, `gpt2`, or `EleutherAI/gpt-neo-125M` with controls for max length, temperature, top-p, top-k, and repetition penalty. |
| **Text-to-Music (CPU)** | `app_music.py` | Generates music from text descriptions via `audiocraft` (`MusicGen`) when installed, with an automatic fallback audio synthesis mode when Audiocraft is unavailable. |
| **3D Visuals Generator (CPU)** | `app_eval.py` | Creates interactive 3D visualizations (Surface, Scatter, Bar, Line, Contour, Mesh, and Animated 3D plots) with customizable color schemes, resolution, wireframe overlay, and transparency using Plotly and Matplotlib. |
| **Riffusion** | `riffusion/` | Bundled [Riffusion](https://github.com/riffusion/riffusion) library for real-time music and audio generation via spectrogram image diffusion, CLI tools, Flask server, and Streamlit playground. |

---

## Project Structure

```text
.
├── app.py                      # Text-to-Image Generator (CPU)
├── app_simple.py               # Simplified Text-to-Image Generator
├── app_text.py                 # Creative Writing Generator (Story, Poem, Dialogue)
├── app_music.py                # Text-to-Music Generator (MusicGen + fallback)
├── app_eval.py                 # 3D Visuals Generator (Plotly / Matplotlib)
├── launcher.py                 # Full AI Creative Suite Launcher
├── launcher_simple.py          # Simplified Launcher (recommended)
├── setup.py                    # Automated CPU dependency setup script
├── quick_fix.py                # Dependency conflict cleanup & reinstall helper
├── test_install.py             # Import verification script for installed packages
├── requirements.txt            # Full CPU requirements
├── requirements_simple.txt     # Lightweight compatibility requirements
├── requiredrequirments.txt     # Additional pinned environment reference
├── HOW TO INSTALL.md           # Detailed installation & troubleshooting guide
├── sample_output.wav           # Sample generated audio output
└── riffusion/                  # Bundled Riffusion package, Streamlit app, & tests
```

---

## Prerequisites

- **Python**: 3.8 or higher
- **RAM**: 8 GB+ recommended for running diffusion and language models on CPU
- **OS**: Windows / Linux / macOS (CPU-only PyTorch wheels configured)

---

## Installation

### Option 1: Automated Setup (Recommended)

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux / macOS
   source venv/bin/activate
   ```

2. Run the setup script (installs NumPy `1.24.3` first to avoid PyTorch compatibility issues, then CPU PyTorch and suite dependencies):
   ```bash
   python setup.py
   ```

3. Verify your installation:
   ```bash
   python test_install.py
   ```

### Option 2: Using Requirements Files

```bash
pip install -r requirements_simple.txt
```
Or for the full set (including `audiocraft`, `optimum`, and `onnxruntime`):
```bash
pip install -r requirements.txt
```

> **Note:** If you encounter NumPy `2.x` or PyTorch version conflicts, run `python quick_fix.py` or refer to [`HOW TO INSTALL.md`](./HOW%20TO%20INSTALL.md) for step-by-step manual instructions.

---

## Quick Start

### Launch via the Suite Launcher

```bash
streamlit run launcher_simple.py
```
*(Or use `streamlit run launcher.py` for the full launcher.)*

### Launch Individual Apps Directly

```bash
streamlit run app.py        # Text-to-Image Generator
streamlit run app_text.py   # Creative Writing Generator
streamlit run app_music.py  # Text-to-Music Generator
streamlit run app_eval.py   # 3D Visuals Generator
```

### Using Bundled Riffusion

See [`riffusion/README.md`](./riffusion/README.md) for Riffusion-specific installation, CLI, Flask server, and Streamlit playground instructions.

---

## CPU Performance Tips

- Use lighter models (`gpt2` or `EleutherAI/gpt-neo-125M` for text) for faster CPU inference.
- Lower inference steps (`20–30`) and keep image dimensions at `512x512` for quicker Stable Diffusion runs.
- Close memory-intensive background applications when loading models on 8 GB RAM machines.

---

## Credits & License

- Built on open-source models and libraries from Hugging Face (`diffusers`, `transformers`), PyTorch, Streamlit, Plotly, and Matplotlib.
- Includes the [Riffusion](https://github.com/riffusion/riffusion) library under `riffusion/` (MIT License — see [`riffusion/LICENSE`](./riffusion/LICENSE) and [`riffusion/CITATION`](./riffusion/CITATION)).
