import streamlit as st
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch
import time
import gc

# Page configuration
st.set_page_config(
    page_title="Story & Poem Generator (CPU Optimized)", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2e8b57;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #f0f8ff;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2e8b57;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
    }
    .story-box {
        background-color: #fff8dc;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #deb887;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">✍️ Creative Writing Generator (CPU Optimized)</h1>', unsafe_allow_html=True)
st.markdown("### Generate creative content with AI! Optimized for speed and quality.")

# Sidebar for advanced options
with st.sidebar:
    st.header("⚙️ Generation Settings")
    
    # Model selection - optimized for CPU
    model_choice = st.selectbox(
        "Select Model",
        [
            "microsoft/DialoGPT-medium",  # Fast and good for conversations
            "gpt2",  # Fast and reliable
            "EleutherAI/gpt-neo-125M",  # Lightweight but effective
        ],
        help="Choose the model for generation"
    )
    
    # Writing type
    writing_type = st.selectbox(
        "Choose writing type", 
        ["Story", "Poem", "Creative Writing", "Dialogue"],
        help="Select the type of content to generate"
    )
    
    # Generation parameters
    max_length = st.slider(
        "Maximum Length", 
        min_value=50, 
        max_value=500, 
        value=200 if writing_type == "Story" else 100,
        help="Length of generated text"
    )
    
    temperature = st.slider(
        "Creativity (Temperature)", 
        min_value=0.1, 
        max_value=1.5, 
        value=0.8,
        help="Higher = more creative, Lower = more focused"
    )
    
    top_p = st.slider(
        "Top-p (Nucleus Sampling)", 
        min_value=0.1, 
        max_value=1.0, 
        value=0.9,
        help="Controls diversity of output"
    )
    
    # Advanced options
    with st.expander("Advanced Options"):
        do_sample = st.checkbox("Enable Sampling", value=True, help="Use sampling instead of greedy decoding")
        top_k = st.slider("Top-k", min_value=1, max_value=100, value=50, help="Limit vocabulary choices")
        repetition_penalty = st.slider("Repetition Penalty", min_value=1.0, max_value=2.0, value=1.1, help="Prevent repetitive text")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    # Dynamic default prompts based on writing type
    default_prompts = {
        "Story": "In a quiet village surrounded by hills, an old storyteller began to speak...",
        "Poem": "The stars whispered secrets to the moon, as night embraced the world...",
        "Creative Writing": "The door creaked open slowly, revealing a room filled with forgotten memories...",
        "Dialogue": "Two friends sat by the fire, discussing their dreams and fears..."
    }
    
    default_prompt = default_prompts.get(writing_type, "Once upon a time...")
    
    prompt = st.text_area(
        "Enter your prompt", 
        default_prompt,
        height=120,
        help="Be descriptive and creative with your prompt"
    )
    
    # Example prompts
    with st.expander("💡 Example Prompts"):
        examples = {
            "Story": [
                "A young detective discovers a mysterious letter in an old library...",
                "In a world where magic is real but hidden, a teenager discovers their powers...",
                "A time traveler arrives in the past, but something feels wrong..."
            ],
            "Poem": [
                "The ocean waves crash against the shore, telling stories of ancient times...",
                "Autumn leaves dance in the wind, painting the world in golden hues...",
                "In the depths of night, dreams take flight on silver wings..."
            ],
            "Creative Writing": [
                "The last bookstore in town held secrets within its dusty shelves...",
                "A photograph found in an attic reveals a family mystery...",
                "The sound of rain on the window brings back forgotten memories..."
            ],
            "Dialogue": [
                "Two strangers meet on a train and share their life stories...",
                "A parent and child have a heart-to-heart conversation about growing up...",
                "Old friends reunite after years apart and reminisce about the past..."
            ]
        }
        
        for example in examples.get(writing_type, []):
            st.write(f"• {example}")

with col2:
    st.markdown("### 🚀 Quick Actions")
    
    # Generate button
    if st.button("✍️ Generate Content", type="primary", use_container_width=True):
        if prompt.strip():
            generate_content = True
        else:
            st.error("Please enter a prompt!")
            generate_content = False
    else:
        generate_content = False
    
    # Quick generation options
    st.markdown("### ⚡ Quick Generate")
    quick_prompts = {
        "Adventure": "A brave explorer discovers an ancient temple in the jungle...",
        "Romance": "Two people meet by chance in a crowded café...",
        "Mystery": "A detective receives an anonymous letter with a cryptic message...",
        "Fantasy": "A young wizard learns to control their magical abilities..."
    }
    
    for genre, quick_prompt in quick_prompts.items():
        if st.button(f"🎭 {genre}", use_container_width=True):
            prompt = quick_prompt
            writing_type = "Story"
            generate_content = True

# Optimized model loading with better caching
@st.cache_resource(show_spinner="Loading AI model (first time only)...")
def load_generator(model_name):
    """Load and optimize the text generation model for CPU"""
    try:
        # Use smaller models for faster CPU processing
        if model_name == "gpt2":
            tokenizer = AutoTokenizer.from_pretrained("gpt2")
            model = AutoModelForCausalLM.from_pretrained("gpt2")
        elif model_name == "microsoft/DialoGPT-medium":
            tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium")
            model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium")
        else:
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModelForCausalLM.from_pretrained(model_name)
        
        # CPU optimizations
        model = model.to("cpu")
        model.eval()
        
        return pipeline(
            "text-generation", 
            model=model, 
            tokenizer=tokenizer, 
            device=-1,  # Force CPU
            torch_dtype=torch.float32
        )
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

# Generation function with progress tracking
def generate_text_with_progress(prompt, model_name, max_len, temp, top_p_val, top_k_val, rep_penalty, do_sampling):
    """Generate text with progress tracking"""
    start_time = time.time()
    
    # Create progress indicators
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Load model
        status_text.text("Loading AI model...")
        generator = load_generator(model_name)
        
        if generator is None:
            return None
        
        progress_bar.progress(25)
        status_text.text("Processing prompt...")
        
        # Prepare generation parameters
        generation_params = {
            "max_length": max_len,
            "do_sample": do_sampling,
            "temperature": temp,
            "top_p": top_p_val,
            "top_k": top_k_val,
            "repetition_penalty": rep_penalty,
            "num_return_sequences": 1,
            "pad_token_id": generator.tokenizer.eos_token_id
        }
        
        progress_bar.progress(50)
        status_text.text("Generating content...")
        
        # Generate text
        with torch.no_grad():
            result = generator(prompt, **generation_params)
        
        progress_bar.progress(100)
        status_text.text("Processing complete!")
        
        generation_time = time.time() - start_time
        
        return result[0]["generated_text"], generation_time
        
    except Exception as e:
        st.error(f"Generation failed: {str(e)}")
        return None, 0
    finally:
        # Clean up memory
        gc.collect()
        torch.cuda.empty_cache() if torch.cuda.is_available() else None

# Main generation logic
if generate_content and prompt.strip():
    st.markdown('<div class="info-box">🚀 Generating your creative content with optimized CPU settings...</div>', unsafe_allow_html=True)
    
    # Generate text
    result = generate_text_with_progress(
        prompt=prompt,
        model_name=model_choice,
        max_len=max_length,
        temp=temperature,
        top_p_val=top_p,
        top_k_val=top_k,
        rep_penalty=repetition_penalty,
        do_sampling=do_sample
    )
    
    if result and result[0]:
        generated_text, gen_time = result
        
        # Display results
        st.markdown('<div class="success-box">✅ Content generated successfully!</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f'<div class="story-box"><h4>📝 Your {writing_type}</h4><p>{generated_text}</p></div>', unsafe_allow_html=True)
            
            # Copy to clipboard button
            st.code(generated_text, language="text")
        
        with col2:
            st.metric("Generation Time", f"{gen_time:.1f}s")
            st.metric("Model", model_choice.split('/')[-1])
            st.metric("Length", len(generated_text.split()))
            st.metric("Type", writing_type)
            
            # Download button
            import io
            text_buffer = io.StringIO()
            text_buffer.write(f"Generated {writing_type}\n")
            text_buffer.write("=" * 50 + "\n\n")
            text_buffer.write(f"Prompt: {prompt}\n\n")
            text_buffer.write(generated_text)
            text_buffer.seek(0)
            
            st.download_button(
                label="📥 Download Text",
                data=text_buffer.getvalue(),
                file_name=f"generated_{writing_type.lower()}_{int(time.time())}.txt",
                mime="text/plain"
            )

# Performance tips
with st.expander("💡 Performance Tips"):
    st.write("""
    **For faster generation:**
    - Use smaller models (GPT-2, DialoGPT-medium)
    - Reduce maximum length
    - Lower temperature for more focused output
    - Use shorter prompts
    
    **For better quality:**
    - Use larger models (GPT-Neo)
    - Increase maximum length
    - Higher temperature for more creativity
    - Be specific and descriptive in prompts
    - Experiment with top-p and top-k values
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    Powered by Transformers • Optimized for CPU • Built with Streamlit
</div>
""", unsafe_allow_html=True)
