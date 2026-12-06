import streamlit as st
import torch
from diffusers import StableDiffusionPipeline
import time
import gc

# Set Streamlit page config
st.set_page_config(
    page_title="Simple Text-to-Image Generator (CPU)", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🎨 Simple Text-to-Image Generator (CPU)</h1>', unsafe_allow_html=True)
st.markdown("### Optimized for CPU-only systems with 8GB+ RAM")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Simple settings
    num_steps = st.slider("Steps", 20, 50, 30, help="More steps = better quality but slower")
    guidance = st.slider("Guidance", 1.0, 20.0, 7.5, help="How closely to follow prompt")
    
    # Image size
    size_choice = st.selectbox("Image Size", ["512x512", "512x768", "768x512"])
    width, height = map(int, size_choice.split('x'))
    
    # Advanced
    with st.expander("Advanced"):
        seed = st.number_input("Seed", value=42, help="Set to -1 for random")
        negative_prompt = st.text_area(
            "Negative Prompt", 
            "blurry, low quality, distorted, ugly, bad anatomy"
        )

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    prompt = st.text_area(
        "Describe your image", 
        "A beautiful sunset over mountains, photorealistic, high quality",
        height=100
    )
    
    # Quick examples
    with st.expander("💡 Quick Examples"):
        examples = [
            "A serene lake with mountains in the background, photorealistic",
            "Cyberpunk city street at night with neon lights",
            "Cute cartoon cat playing with yarn, vibrant colors",
            "Portrait of a wise old wizard, fantasy art style"
        ]
        for example in examples:
            if st.button(example, use_container_width=True):
                prompt = example

with col2:
    st.markdown("### 🚀 Generate")
    if st.button("🎨 Create Image", type="primary", use_container_width=True):
        if prompt.strip():
            generate = True
        else:
            st.error("Please enter a description!")
            generate = False
    else:
        generate = False

# Simple pipeline loading
@st.cache_resource(show_spinner="Loading model...")
def load_simple_pipeline():
    """Load a simple, CPU-optimized pipeline"""
    try:
        # Use the most reliable model
        model_id = "CompVis/stable-diffusion-v1-4"
        
        # Load with minimal settings
        pipe = StableDiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.float32,
            safety_checker=None,
            requires_safety_checker=False
        )
        
        # Force CPU
        pipe = pipe.to("cpu")
        
        # Basic optimizations
        pipe.enable_attention_slicing()
        
        return pipe
    except Exception as e:
        st.error(f"Failed to load model: {str(e)}")
        return None

# Simple generation
def generate_simple_image(prompt, negative_prompt, steps, guidance, width, height, seed):
    """Generate image with simple approach"""
    start_time = time.time()
    
    # Progress
    progress = st.progress(0)
    status = st.empty()
    
    try:
        # Load model
        status.text("Loading model...")
        pipe = load_simple_pipeline()
        
        if pipe is None:
            return None, 0
        
        progress.progress(25)
        status.text("Generating...")
        
        # Set seed
        if seed != -1:
            torch.manual_seed(seed)
        
        # Generate
        with torch.no_grad():
            result = pipe(
                prompt=prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=steps,
                guidance_scale=guidance,
                width=width,
                height=height
            )
        
        progress.progress(100)
        status.text("Done!")
        
        gen_time = time.time() - start_time
        return result.images[0], gen_time
        
    except Exception as e:
        st.error(f"Generation failed: {str(e)}")
        return None, 0
    finally:
        gc.collect()

# Main logic
if generate and prompt.strip():
    st.markdown('<div class="info-box">🚀 Generating your image...</div>', unsafe_allow_html=True)
    
    result = generate_simple_image(
        prompt=prompt,
        negative_prompt=negative_prompt,
        steps=num_steps,
        guidance=guidance,
        width=width,
        height=height,
        seed=seed
    )
    
    if result and result[0]:
        image, gen_time = result
        
        st.markdown('<div class="success-box">✅ Image created!</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.image(image, caption=prompt, use_column_width=True)
        
        with col2:
            st.metric("Time", f"{gen_time:.1f}s")
            st.metric("Steps", num_steps)
            st.metric("Size", f"{width}x{height}")
            
            # Download
            import io
            buf = io.BytesIO()
            image.save(buf, format='PNG')
            buf.seek(0)
            st.download_button(
                "📥 Download",
                buf.getvalue(),
                f"image_{int(time.time())}.png",
                "image/png"
            )

# Tips
with st.expander("💡 Tips"):
    st.write("""
    **For faster generation:**
    - Use 20-30 steps
    - Be specific in your description
    - Use negative prompts to avoid unwanted elements
    
    **For better quality:**
    - Use 40-50 steps
    - Add quality keywords like "photorealistic", "high quality"
    - Be descriptive about what you want
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    Simple CPU-Optimized Text-to-Image Generator
</div>
""", unsafe_allow_html=True)
