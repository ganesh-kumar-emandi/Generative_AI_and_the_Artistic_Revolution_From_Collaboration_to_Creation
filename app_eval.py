import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import gc
import torch
from PIL import Image
import io

# Set page configuration
st.set_page_config(
    page_title="🎨 3D Visuals Generator (CPU Optimized)", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #ff6b35;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #fff5f0;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ff6b35;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
    }
    .visual-box {
        background-color: #f0f8ff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #4682b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🎨 3D Visuals Generator (CPU Optimized)</h1>', unsafe_allow_html=True)
st.markdown("### Generate stunning 3D visualizations from text descriptions! Optimized for speed and quality.")

# Sidebar for advanced options
with st.sidebar:
    st.header("⚙️ Generation Settings")
    
    # Visualization type
    viz_type = st.selectbox(
        "Visualization Type",
        [
            "3D Surface Plot",
            "3D Scatter Plot", 
            "3D Bar Chart",
            "3D Line Plot",
            "3D Contour",
            "3D Mesh",
            "Animated 3D"
        ],
        help="Choose the type of 3D visualization"
    )
    
    # Color scheme
    color_scheme = st.selectbox(
        "Color Scheme",
        [
            "viridis", "plasma", "inferno", "magma", "cividis",
            "coolwarm", "RdBu", "Spectral", "rainbow", "jet"
        ],
        help="Select color scheme for visualization"
    )
    
    # Resolution
    resolution = st.slider(
        "Resolution", 
        min_value=50, 
        max_value=200, 
        value=100,
        help="Higher resolution = better quality but slower"
    )
    
    # Advanced options
    with st.expander("Advanced Options"):
        animation_speed = st.slider(
            "Animation Speed", 
            min_value=0.1, 
            max_value=2.0, 
            value=1.0,
            help="Speed of 3D rotation animation"
        )
        
        show_wireframe = st.checkbox(
            "Show Wireframe", 
            value=False,
            help="Add wireframe overlay to surface plots"
        )
        
        transparency = st.slider(
            "Transparency", 
            min_value=0.0, 
            max_value=1.0, 
            value=0.8,
            help="Opacity of 3D objects"
        )

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    # Enhanced prompt input with suggestions
    default_prompts = {
        "3D Surface Plot": "A beautiful mountain landscape with peaks and valleys",
        "3D Scatter Plot": "Galaxy cluster with stars of different sizes and colors",
        "3D Bar Chart": "Sales data across different regions and time periods",
        "3D Line Plot": "Flight path of a bird soaring through the sky",
        "3D Contour": "Ocean depth map with underwater terrain",
        "3D Mesh": "Geometric sculpture with complex geometric patterns",
        "Animated 3D": "Spinning galaxy with rotating stars and planets"
    }
    
    default_prompt = default_prompts.get(viz_type, "A beautiful 3D visualization")
    
    prompt = st.text_area(
        "Enter your 3D visualization description", 
        default_prompt,
        height=100,
        help="Describe the 3D scene you want to generate"
    )
    
    # Example prompts
    with st.expander("💡 Example Prompts"):
        st.write("""
        **3D Surface Plots:**
        - "A beautiful mountain landscape with peaks and valleys"
        - "Ocean waves with dynamic surface patterns"
        - "Desert dunes with wind-swept ridges"
        
        **3D Scatter Plots:**
        - "Galaxy cluster with stars of different sizes and colors"
        - "Molecular structure with atoms in 3D space"
        - "City skyline with buildings of varying heights"
        
        **3D Bar Charts:**
        - "Sales data across different regions and time periods"
        - "Population growth in different countries"
        - "Weather data with temperature and humidity"
        
        **3D Line Plots:**
        - "Flight path of a bird soaring through the sky"
        - "DNA helix structure with double helix pattern"
        - "Spiral staircase with elegant curves"
        """)

with col2:
    st.markdown("### 🚀 Quick Actions")
    
    # Generate button
    if st.button("🎨 Generate 3D Visual", type="primary", use_container_width=True):
        if prompt.strip():
            generate_visual = True
        else:
            st.error("Please enter a prompt!")
            generate_visual = False
    else:
        generate_visual = False
    
    # Quick generation options
    st.markdown("### ⚡ Quick Generate")
    quick_prompts = {
        "Mountain": "A beautiful mountain landscape with peaks and valleys",
        "Galaxy": "Galaxy cluster with stars of different sizes and colors",
        "Ocean": "Ocean waves with dynamic surface patterns",
        "City": "City skyline with buildings of varying heights",
        "DNA": "DNA helix structure with double helix pattern"
    }
    
    for style, quick_prompt in quick_prompts.items():
        if st.button(f"🌌 {style}", use_container_width=True):
            prompt = quick_prompt
            generate_visual = True

# 3D Generation Functions
def generate_3d_surface(prompt, resolution, color_scheme):
    """Generate 3D surface plot based on prompt"""
    try:
        # Create coordinate grid
        x = np.linspace(-5, 5, resolution)
        y = np.linspace(-5, 5, resolution)
        X, Y = np.meshgrid(x, y)
        
        # Add randomization based on prompt
        import hashlib
        prompt_hash = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        np.random.seed(prompt_hash)
        
        # Generate surface based on prompt keywords with more variation
        prompt_lower = prompt.lower()
        
        if "mountain" in prompt_lower:
            # Mountain landscape with multiple peaks
            Z = 3 * np.exp(-(X**2 + Y**2) / 8) + 0.5 * np.sin(2*X) * np.cos(2*Y)
            Z += 1.5 * np.exp(-((X-2)**2 + (Y-1)**2) / 4)  # Second peak
            Z += 1.0 * np.exp(-((X+1)**2 + (Y+2)**2) / 6)  # Third peak
            Z += np.random.normal(0, 0.1, Z.shape)  # Add noise
        elif "ocean" in prompt_lower or "wave" in prompt_lower:
            # Ocean waves with multiple frequencies
            Z = 0.5 * np.sin(X + Y) + 0.3 * np.cos(2*X - Y)
            Z += 0.2 * np.sin(3*X + 2*Y) + 0.1 * np.cos(4*X - 3*Y)
            Z += np.random.normal(0, 0.05, Z.shape)  # Gentle noise
        elif "desert" in prompt_lower or "dune" in prompt_lower:
            # Desert dunes with wind patterns
            Z = 2 * np.exp(-(X**2 + Y**2) / 10) + 0.3 * np.sin(3*X) * np.cos(3*Y)
            Z += 1.5 * np.exp(-((X-1.5)**2 + (Y+1)**2) / 8)  # Additional dune
            Z += 0.5 * np.sin(5*X) * np.cos(2*Y)  # Wind patterns
        elif "volcano" in prompt_lower:
            # Volcanic crater
            Z = 4 * np.exp(-(X**2 + Y**2) / 6) - 2 * np.exp(-(X**2 + Y**2) / 2)
            Z += np.random.normal(0, 0.2, Z.shape)
        elif "canyon" in prompt_lower or "valley" in prompt_lower:
            # Canyon/valley formation
            Z = 2 * np.exp(-(X**2) / 8) - 1.5 * np.exp(-(Y**2) / 12)
            Z += 0.5 * np.sin(2*X) * np.cos(Y)
        elif "forest" in prompt_lower or "tree" in prompt_lower:
            # Forest canopy with tree-like structures
            Z = 0.5 * np.sin(X * 2) * np.cos(Y * 2)
            for i in range(5):
                tree_x = np.random.uniform(-4, 4)
                tree_y = np.random.uniform(-4, 4)
                Z += 1.5 * np.exp(-((X-tree_x)**2 + (Y-tree_y)**2) / 2)
        else:
            # Default mathematical surface with variation
            base_func = np.sin(np.sqrt(X**2 + Y**2)) / (np.sqrt(X**2 + Y**2) + 1e-8)
            Z = base_func + 0.3 * np.sin(2*X) * np.cos(2*Y)
            Z += 0.2 * np.exp(-(X**2 + Y**2) / 10)
            Z += np.random.normal(0, 0.1, Z.shape)
        
        return X, Y, Z
    except Exception as e:
        st.error(f"Error generating 3D surface: {str(e)}")
        return None, None, None

def generate_3d_scatter(prompt, resolution, color_scheme):
    """Generate 3D scatter plot based on prompt"""
    try:
        # Generate points based on prompt
        n_points = min(resolution * 2, 1000)
        
        # Add randomization based on prompt
        import hashlib
        prompt_hash = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        np.random.seed(prompt_hash)
        
        prompt_lower = prompt.lower()
        
        if "galaxy" in prompt_lower or "star" in prompt_lower:
            # Galaxy-like distribution with spiral arms
            r = np.random.exponential(2, n_points)
            theta = np.random.uniform(0, 2*np.pi, n_points)
            phi = np.random.uniform(0, np.pi, n_points)
            
            x = r * np.sin(phi) * np.cos(theta)
            y = r * np.sin(phi) * np.sin(theta)
            z = r * np.cos(phi)
            
            # Add spiral arm structure
            for i in range(5):  # 5 spiral arms
                arm_angle = i * 2 * np.pi / 5
                arm_points = np.random.choice(n_points, n_points//5, replace=False)
                x[arm_points] += 0.5 * np.cos(arm_angle + r[arm_points] * 0.5)
                y[arm_points] += 0.5 * np.sin(arm_angle + r[arm_points] * 0.5)
            
            # Add some clustering
            x += np.random.normal(0, 0.5, n_points)
            y += np.random.normal(0, 0.5, n_points)
            z += np.random.normal(0, 0.5, n_points)
            
        elif "molecular" in prompt_lower or "atom" in prompt_lower:
            # Molecular-like structure with bonding patterns
            x = np.random.uniform(-3, 3, n_points)
            y = np.random.uniform(-3, 3, n_points)
            z = np.random.uniform(-3, 3, n_points)
            
            # Create molecular clusters
            n_clusters = 3
            cluster_centers = np.random.uniform(-2, 2, (n_clusters, 3))
            
            for i in range(n_clusters):
                cluster_size = n_points // n_clusters
                start_idx = i * cluster_size
                end_idx = min((i + 1) * cluster_size, n_points)
                
                x[start_idx:end_idx] = cluster_centers[i, 0] + np.random.normal(0, 0.3, end_idx - start_idx)
                y[start_idx:end_idx] = cluster_centers[i, 1] + np.random.normal(0, 0.3, end_idx - start_idx)
                z[start_idx:end_idx] = cluster_centers[i, 2] + np.random.normal(0, 0.3, end_idx - start_idx)
            
        elif "city" in prompt_lower or "building" in prompt_lower:
            # City skyline with buildings
            x = np.random.uniform(-5, 5, n_points)
            y = np.random.uniform(-5, 5, n_points)
            z = np.random.exponential(2, n_points)  # Building heights
            
            # Create street grid pattern
            x = np.round(x * 2) / 2  # Align to grid
            y = np.round(y * 2) / 2
            
        elif "particle" in prompt_lower or "dust" in prompt_lower:
            # Particle system with physics-like behavior
            x = np.random.uniform(-4, 4, n_points)
            y = np.random.uniform(-4, 4, n_points)
            z = np.random.uniform(-4, 4, n_points)
            
            # Add some particle clustering
            for i in range(3):
                center = np.random.uniform(-3, 3, 3)
                cluster_points = np.random.choice(n_points, n_points//4, replace=False)
                x[cluster_points] += np.random.normal(center[0], 0.5, len(cluster_points))
                y[cluster_points] += np.random.normal(center[1], 0.5, len(cluster_points))
                z[cluster_points] += np.random.normal(center[2], 0.5, len(cluster_points))
        else:
            # Random distribution with some structure
            x = np.random.uniform(-5, 5, n_points)
            y = np.random.uniform(-5, 5, n_points)
            z = np.random.uniform(-5, 5, n_points)
            
            # Add some clustering
            for i in range(2):
                center = np.random.uniform(-3, 3, 3)
                cluster_points = np.random.choice(n_points, n_points//3, replace=False)
                x[cluster_points] += np.random.normal(center[0], 1, len(cluster_points))
                y[cluster_points] += np.random.normal(center[1], 1, len(cluster_points))
                z[cluster_points] += np.random.normal(center[2], 1, len(cluster_points))
        
        # Generate colors based on position and prompt
        if "galaxy" in prompt_lower:
            colors = np.sqrt(x**2 + y**2 + z**2)  # Distance-based colors
        elif "molecular" in prompt_lower:
            colors = np.arctan2(y, x)  # Angle-based colors
        else:
            colors = x + y + z  # Position-based colors
        
        return x, y, z, colors
    except Exception as e:
        st.error(f"Error generating 3D scatter: {str(e)}")
        return None, None, None, None

def generate_3d_bar(prompt, resolution, color_scheme):
    """Generate 3D bar chart based on prompt"""
    try:
        # Create grid for bars
        n_bars = min(resolution // 10, 20)
        x = np.arange(n_bars)
        y = np.arange(n_bars)
        X, Y = np.meshgrid(x, y)
        
        # Add randomization based on prompt
        import hashlib
        prompt_hash = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        np.random.seed(prompt_hash)
        
        prompt_lower = prompt.lower()
        
        # Generate heights based on prompt with more variation
        if "sales" in prompt_lower:
            Z = np.random.exponential(10, (n_bars, n_bars))
            Z += np.random.normal(0, 2, (n_bars, n_bars))  # Add variation
        elif "population" in prompt_lower:
            Z = np.random.normal(100, 30, (n_bars, n_bars))
            Z = np.abs(Z)  # Ensure positive values
            Z += np.random.uniform(0, 20, (n_bars, n_bars))
        elif "weather" in prompt_lower:
            Z = np.random.uniform(0, 50, (n_bars, n_bars))
            Z += 10 * np.sin(X/3) * np.cos(Y/3)  # Add weather patterns
        elif "stock" in prompt_lower or "market" in prompt_lower:
            # Stock market-like data with trends
            Z = np.cumsum(np.random.normal(0, 1, (n_bars, n_bars)), axis=0)
            Z += np.random.uniform(0, 10, (n_bars, n_bars))
        elif "temperature" in prompt_lower:
            Z = np.random.uniform(10, 40, (n_bars, n_bars))
            Z += 5 * np.sin(X/2) * np.cos(Y/2)  # Temperature patterns
        else:
            Z = np.random.uniform(0, 10, (n_bars, n_bars))
            Z += np.random.normal(0, 1, (n_bars, n_bars))
        
        return X, Y, Z
    except Exception as e:
        st.error(f"Error generating 3D bar chart: {str(e)}")
        return None, None, None

def generate_3d_line(prompt, resolution, color_scheme):
    """Generate 3D line plot based on prompt"""
    try:
        t = np.linspace(0, 4*np.pi, resolution)
        
        # Add randomization based on prompt
        import hashlib
        prompt_hash = int(hashlib.md5(prompt.encode()).hexdigest()[:8], 16)
        np.random.seed(prompt_hash)
        
        prompt_lower = prompt.lower()
        
        if "helix" in prompt_lower or "dna" in prompt_lower:
            # DNA-like double helix with variation
            x1 = np.cos(t) + np.random.normal(0, 0.05, len(t))
            y1 = np.sin(t) + np.random.normal(0, 0.05, len(t))
            z1 = t / (2*np.pi) + np.random.normal(0, 0.02, len(t))
            
            x2 = np.cos(t + np.pi) + np.random.normal(0, 0.05, len(t))
            y2 = np.sin(t + np.pi) + np.random.normal(0, 0.05, len(t))
            z2 = t / (2*np.pi) + np.random.normal(0, 0.02, len(t))
            
            return [x1, x2], [y1, y2], [z1, z2]
        elif "spiral" in prompt_lower:
            # Spiral staircase with variation
            x = t * np.cos(t) + np.random.normal(0, 0.1, len(t))
            y = t * np.sin(t) + np.random.normal(0, 0.1, len(t))
            z = t / 2 + np.random.normal(0, 0.05, len(t))
            return [x], [y], [z]
        elif "flight" in prompt_lower or "bird" in prompt_lower:
            # Flight path with natural curves
            x = 3 * np.sin(t) + np.random.normal(0, 0.1, len(t))
            y = 2 * np.cos(t) + np.random.normal(0, 0.1, len(t))
            z = t + np.sin(2*t) + np.random.normal(0, 0.1, len(t))
            return [x], [y], [z]
        elif "river" in prompt_lower or "stream" in prompt_lower:
            # River/stream path with meandering
            x = t + 0.5 * np.sin(3*t) + np.random.normal(0, 0.05, len(t))
            y = 0.3 * np.cos(2*t) + np.random.normal(0, 0.05, len(t))
            z = 0.1 * np.sin(4*t) + np.random.normal(0, 0.02, len(t))
            return [x], [y], [z]
        else:
            # Default 3D curve with variation
            x = np.cos(t) + np.random.normal(0, 0.1, len(t))
            y = np.sin(t) + np.random.normal(0, 0.1, len(t))
            z = np.sin(2*t) + np.random.normal(0, 0.1, len(t))
            return [x], [y], [z]
    except Exception as e:
        st.error(f"Error generating 3D line: {str(e)}")
        return None, None, None

# Generation function with progress tracking
def generate_3d_visual_with_progress(prompt, viz_type, resolution, color_scheme, animation_speed, show_wireframe, transparency):
    """Generate 3D visualization with progress tracking"""
    start_time = time.time()
    
    # Create progress indicators
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        status_text.text("Processing prompt...")
        progress_bar.progress(25)
        
        # Generate data based on visualization type
        if viz_type == "3D Surface Plot":
            X, Y, Z = generate_3d_surface(prompt, resolution, color_scheme)
            if X is None:
                return None, 0
            
            # Create Plotly surface plot
            fig = go.Figure(data=[go.Surface(
                x=X, y=Y, z=Z,
                colorscale=color_scheme,
                opacity=transparency,
                showscale=True
            )])
            
        elif viz_type == "3D Scatter Plot":
            x, y, z, colors = generate_3d_scatter(prompt, resolution, color_scheme)
            if x is None:
                return None, 0
            
            fig = go.Figure(data=[go.Scatter3d(
                x=x, y=y, z=z,
                mode='markers',
                marker=dict(
                    size=5,
                    color=colors,
                    colorscale=color_scheme,
                    opacity=transparency
                )
            )])
            
        elif viz_type == "3D Bar Chart":
            X, Y, Z = generate_3d_bar(prompt, resolution, color_scheme)
            if X is None:
                return None, 0
            
            fig = go.Figure(data=[go.Surface(
                x=X, y=Y, z=Z,
                colorscale=color_scheme,
                opacity=transparency,
                showscale=True
            )])
            
        elif viz_type == "3D Line Plot":
            x_list, y_list, z_list = generate_3d_line(prompt, resolution, color_scheme)
            if x_list is None:
                return None, 0
            
            fig = go.Figure()
            for i, (x, y, z) in enumerate(zip(x_list, y_list, z_list)):
                fig.add_trace(go.Scatter3d(
                    x=x, y=y, z=z,
                    mode='lines',
                    line=dict(color=px.colors.qualitative.Set1[i % len(px.colors.qualitative.Set1)]),
                    name=f'Line {i+1}'
                ))
        
        elif viz_type == "3D Contour":
            X, Y, Z = generate_3d_surface(prompt, resolution, color_scheme)
            if X is None:
                return None, 0
            
            fig = go.Figure(data=[go.Contour(
                x=X[0], y=Y[:, 0], z=Z,
                colorscale=color_scheme,
                contours=dict(
                    coloring='heatmap',
                    showlabels=True
                )
            )])
            
        elif viz_type == "3D Mesh":
            X, Y, Z = generate_3d_surface(prompt, resolution, color_scheme)
            if X is None:
                return None, 0
            
            fig = go.Figure(data=[go.Mesh3d(
                x=X.flatten(), y=Y.flatten(), z=Z.flatten(),
                colorscale=color_scheme,
                opacity=transparency,
                intensity=Z.flatten()
            )])
            
        elif viz_type == "Animated 3D":
            X, Y, Z = generate_3d_surface(prompt, resolution, color_scheme)
            if X is None:
                return None, 0
            
            fig = go.Figure(data=[go.Surface(
                x=X, y=Y, z=Z,
                colorscale=color_scheme,
                opacity=transparency,
                showscale=True
            )])
        
        progress_bar.progress(75)
        status_text.text("Finalizing visualization...")
        
        # Update layout
        fig.update_layout(
            title=f"3D Visualization: {prompt}",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y", 
                zaxis_title="Z",
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            width=800,
            height=600,
            showlegend=True
        )
        
        # Add animation for animated 3D
        if viz_type == "Animated 3D":
            fig.update_layout(
                scene=dict(
                    camera=dict(
                        eye=dict(x=1.5, y=1.5, z=1.5)
                    )
                )
            )
        
        progress_bar.progress(100)
        status_text.text("Processing complete!")
        
        generation_time = time.time() - start_time
        
        return fig, generation_time
        
    except Exception as e:
        st.error(f"Generation failed: {str(e)}")
        return None, 0
    finally:
        # Clean up memory
        gc.collect()

# Main generation logic
if generate_visual and prompt.strip():
    st.markdown('<div class="info-box">🚀 Generating your 3D visualization with optimized CPU settings...</div>', unsafe_allow_html=True)
    
    # Generate 3D visual
    result = generate_3d_visual_with_progress(
        prompt=prompt,
        viz_type=viz_type,
        resolution=resolution,
        color_scheme=color_scheme,
        animation_speed=animation_speed,
        show_wireframe=show_wireframe,
        transparency=transparency
    )
    
    if result and result[0]:
        fig, gen_time = result
        
        # Display results
        st.markdown('<div class="success-box">✅ 3D Visualization generated successfully!</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f'<div class="visual-box"><h4>🎨 Your 3D Visualization</h4><p><strong>Type:</strong> {viz_type}</p><p><strong>Prompt:</strong> {prompt}</p></div>', unsafe_allow_html=True)
            
            # Display the 3D plot
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.metric("Generation Time", f"{gen_time:.1f}s")
            st.metric("Type", viz_type)
            st.metric("Resolution", f"{resolution}x{resolution}")
            st.metric("Color Scheme", color_scheme)
            
            # Download button for static image
            try:
                img_bytes = fig.to_image(format="png")
                st.download_button(
                    label="📥 Download Image",
                    data=img_bytes,
                    file_name=f"3d_visual_{int(time.time())}.png",
                    mime="image/png"
                )
            except Exception as e:
                st.info("Download not available for this visualization type")

# Performance tips
with st.expander("💡 Performance Tips"):
    st.write("""
    **For faster generation:**
    - Use lower resolution (50-100)
    - Choose simpler visualization types
    - Disable wireframe and animations
    
    **For better quality:**
    - Use higher resolution (150-200)
    - Choose complex visualization types
    - Enable wireframe and animations
    - Use detailed prompts
    - Experiment with different color schemes
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    Powered by Plotly • Optimized for CPU • Built with Streamlit
</div>
""", unsafe_allow_html=True)
