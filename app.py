import streamlit as st
import requests
import json
import time
import base64
import io
import os
from datetime import datetime

st.set_page_config(
    page_title="ShadowGRID - Personal AI Assistant", 
    page_icon="💀", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dynamic CSS based on user preferences
def get_color_scheme(theme, color_scheme):
    schemes = {
        "cyberpunk": {
            "primary": "#00ffff",
            "secondary": "#ff00ff", 
            "accent": "#ffff00",
            "bg1": "#0a0a0a",
            "bg2": "#1a1a2e",
            "bg3": "#16213e",
            "bg4": "#0f3460"
        },
        "neon": {
            "primary": "#00ff41",
            "secondary": "#ff0080",
            "accent": "#00ffff",
            "bg1": "#000000",
            "bg2": "#0d1117",
            "bg3": "#161b22",
            "bg4": "#21262d"
        },
        "ocean": {
            "primary": "#00bfff",
            "secondary": "#0080ff",
            "accent": "#40e0d0",
            "bg1": "#001122",
            "bg2": "#002244",
            "bg3": "#003366",
            "bg4": "#004488"
        },
        "fire": {
            "primary": "#ff4500",
            "secondary": "#ff6347",
            "accent": "#ffd700",
            "bg1": "#1a0000",
            "bg2": "#2d0000",
            "bg3": "#400000",
            "bg4": "#660000"
        },
        "forest": {
            "primary": "#00ff7f",
            "secondary": "#32cd32",
            "accent": "#90ee90",
            "bg1": "#001100",
            "bg2": "#002200",
            "bg3": "#003300",
            "bg4": "#004400"
        },
        "purple": {
            "primary": "#8a2be2",
            "secondary": "#da70d6",
            "accent": "#ff69b4",
            "bg1": "#1a001a",
            "bg2": "#2d002d",
            "bg3": "#400040",
            "bg4": "#660066"
        },
        "gold": {
            "primary": "#ffd700",
            "secondary": "#ffa500",
            "accent": "#ffff00",
            "bg1": "#1a1a00",
            "bg2": "#2d2d00",
            "bg3": "#404000",
            "bg4": "#666600"
        }
    }
    
    if theme == "light":
        light_schemes = {
            "cyberpunk": {
                "primary": "#0066cc",
                "secondary": "#cc0066",
                "accent": "#ff9900",
                "bg1": "#ffffff",
                "bg2": "#f5f5f5",
                "bg3": "#eeeeee",
                "bg4": "#e0e0e0",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            },
            "neon": {
                "primary": "#00aa55",
                "secondary": "#cc0066",
                "accent": "#0066cc",
                "bg1": "#ffffff",
                "bg2": "#f8f8f8",
                "bg3": "#f0f0f0",
                "bg4": "#e8e8e8",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            },
            "ocean": {
                "primary": "#0066cc",
                "secondary": "#0088ff",
                "accent": "#00aacc",
                "bg1": "#f0f8ff",
                "bg2": "#e6f2ff",
                "bg3": "#cce6ff",
                "bg4": "#b3d9ff",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            },
            "fire": {
                "primary": "#cc3300",
                "secondary": "#ff6347",
                "accent": "#ff9900",
                "bg1": "#fff5f0",
                "bg2": "#ffe6e0",
                "bg3": "#ffd0c0",
                "bg4": "#ffb8a0",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            },
            "forest": {
                "primary": "#00aa55",
                "secondary": "#228b22",
                "accent": "#66cc66",
                "bg1": "#f0fff0",
                "bg2": "#e6ffe6",
                "bg3": "#ccffcc",
                "bg4": "#b3ffb3",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            },
            "purple": {
                "primary": "#7722cc",
                "secondary": "#aa44dd",
                "accent": "#cc66ff",
                "bg1": "#f8f0ff",
                "bg2": "#f0e6ff",
                "bg3": "#e0ccff",
                "bg4": "#d0b3ff",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            },
            "gold": {
                "primary": "#cc9900",
                "secondary": "#ff9900",
                "accent": "#ffcc00",
                "bg1": "#fffef0",
                "bg2": "#fffae6",
                "bg3": "#fff0cc",
                "bg4": "#ffe6b3",
                "text": "#1a1a1a",
                "text_secondary": "#333333"
            }
        }
        scheme = light_schemes.get(color_scheme, light_schemes["cyberpunk"])
    else:
        scheme = schemes.get(color_scheme, schemes["cyberpunk"])
        scheme["text"] = "#ffffff"
        scheme["text_secondary"] = "#e0e0e0"
    
    return scheme

def get_background_animation(animation_type, colors, theme):
    opacity = "40" if theme == "light" else "20"
    
    animations = {
        "particles": f"""
            body::before {{
                content: '';
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: radial-gradient(circle, {colors['primary']}{opacity} 2px, transparent 2px);
                background-size: 50px 50px;
                animation: float 20s linear infinite;
                pointer-events: none;
                z-index: 0;
            }}
            @keyframes float {{
                0%% {{ transform: translate(0, 0); }}
                100%% {{ transform: translate(50px, 50px); }}
            }}
        """,
        "matrix": f"""
            body::before {{
                content: '';
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background-image: 
                    linear-gradient({colors['primary']}{opacity} 2px, transparent 2px),
                    linear-gradient(90deg, {colors['primary']}{opacity} 2px, transparent 2px);
                background-size: 50px 50px;
                animation: matrixMove 20s linear infinite;
                pointer-events: none;
                z-index: 0;
            }}
            @keyframes matrixMove {{
                0%% {{ transform: translate(0, 0); }}
                100%% {{ transform: translate(50px, 50px); }}
            }}
        """,
        "geometric": f"""
            body::before {{
                content: '';
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: 
                    radial-gradient(circle at 20%% 80%%, {colors['primary']}30 0%%, transparent 50%%),
                    radial-gradient(circle at 80%% 20%%, {colors['secondary']}30 0%%, transparent 50%%),
                    radial-gradient(circle at 40%% 40%%, {colors['accent']}20 0%%, transparent 50%%);
                animation: geometric 15s ease-in-out infinite;
                pointer-events: none;
                z-index: 0;
            }}
            @keyframes geometric {{
                0%%, 100%% {{ transform: scale(1) rotate(0deg); }}
                50%% {{ transform: scale(1.1) rotate(180deg); }}
            }}
        """,
        "waves": f"""
            body::before {{
                content: '';
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: linear-gradient(45deg, {colors['primary']}20, {colors['secondary']}20, {colors['accent']}20);
                background-size: 400%% 400%%;
                animation: waves 8s ease infinite;
                pointer-events: none;
                z-index: 0;
            }}
            @keyframes waves {{
                0%% {{ background-position: 0%% 50%%; }}
                50%% {{ background-position: 100%% 50%%; }}
                100%% {{ background-position: 0%% 50%%; }}
            }}
        """,
        "stars": f"""
            body::before {{
                content: '';
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: 
                    radial-gradient(circle 3px at 20px 30px, {colors['primary']}, transparent),
                    radial-gradient(circle 3px at 60px 70px, {colors['secondary']}, transparent),
                    radial-gradient(circle 2px at 90px 40px, {colors['accent']}, transparent),
                    radial-gradient(circle 2px at 130px 80px, {colors['primary']}, transparent),
                    radial-gradient(circle 3px at 180px 20px, {colors['secondary']}, transparent),
                    radial-gradient(circle 2px at 140px 100px, {colors['accent']}, transparent);
                background-repeat: repeat;
                background-size: 200px 120px;
                animation: stars 25s linear infinite;
                pointer-events: none;
                z-index: 0;
            }}
            @keyframes stars {{
                0%% {{ transform: translateY(0); }}
                100%% {{ transform: translateY(-120px); }}
            }}
        """,
        "none": ""
    }
    return animations.get(animation_type, "")

# Get current settings
current_theme = st.session_state.get("theme", "dark")
current_color_scheme = st.session_state.get("color_scheme", "cyberpunk")
current_animation = st.session_state.get("background_animation", "particles")

# Get color scheme
colors = get_color_scheme(current_theme, current_color_scheme)

# Custom CSS for enhanced styling
st.markdown(f"""
<style>
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    
    .main .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1000px;
        position: relative;
        z-index: 1;
    }}
    
    body {{
        background: linear-gradient(-45deg, {colors['bg1']}, {colors['bg2']}, {colors['bg3']}, {colors['bg4']});
        background-size: 400%% 400%%;
        animation: gradientShift 15s ease infinite;
    }}
    
    {get_background_animation(current_animation, colors, current_theme)}
    
    @keyframes gradientShift {{
        0%% {{ background-position: 0%% 50%%; }}
        50%% {{ background-position: 100%% 50%%; }}
        100%% {{ background-position: 0%% 50%%; }}
    }}
    
    .title-container {{
        text-align: center;
        margin-bottom: 2rem;
        padding: 2rem;
        background: {'rgba(255, 255, 255, 0.7)' if current_theme == 'light' else 'rgba(0, 0, 0, 0.4)'};
        border-radius: 20px;
        border: 2px solid {colors['primary']}30;
        box-shadow: 0 8px 32px {colors['primary']}30;
    }}
    
    .main-title {{
        font-size: 4rem;
        font-weight: 900;
        background: linear-gradient(45deg, {colors['primary']}, {colors['secondary']}, {colors['accent']}, {colors['primary']});
        background-size: 300%% 300%%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: gradientShift 3s ease infinite;
        margin-bottom: 0.5rem;
        text-shadow: 
            0 0 20px {colors['primary']}80,
            0 0 40px {colors['secondary']}60,
            0 0 60px {colors['accent']}40;
        letter-spacing: 2px;
        text-transform: uppercase;
    }}
    
    .subtitle {{
        color: {colors['primary']};
        font-size: 1.2rem;
        margin-top: 0.5rem;
        opacity: 0.9;
        text-shadow: 0 0 10px {colors['primary']}50;
    }}
    
    .user-message {{
        background: {'rgba(255, 255, 255, 0.9)' if current_theme == 'light' else 'rgba(0, 0, 0, 0.6)'};
        color: {colors['text']};
        padding: 1rem 1.5rem;
        border-radius: 20px 5px 20px 20px;
        margin: 1rem 0 1rem auto;
        border: 2px solid {colors['primary']}40;
        box-shadow: 0 4px 15px {colors['primary']}30;
        max-width: 70%;
        text-align: right;
    }}
    
    .bot-message {{
        background: {'rgba(240, 240, 240, 0.9)' if current_theme == 'light' else 'rgba(0, 0, 0, 0.6)'};
        color: {colors['text']};
        padding: 1rem 1.5rem;
        border-radius: 20px 20px 5px 20px;
        margin: 1rem auto 1rem 0;
        border: 2px solid {colors['secondary']}40;
        box-shadow: 0 4px 15px {colors['secondary']}30;
        max-width: 70%;
        text-align: left;
    }}
    
    .stTextInput > div > div > input {{
        background: {'rgba(255, 255, 255, 0.8)' if current_theme == 'light' else 'rgba(0, 0, 0, 0.4)'};
        border: 2px solid {colors['primary']}30;
        border-radius: 25px;
        color: {colors['text']};
        padding: 1rem;
        font-size: 1.1rem;
    }}
    
    .stTextInput > div > div > input:focus {{
        border-color: {colors['primary']};
        box-shadow: 0 0 20px {colors['primary']}50;
    }}
    
    .stButton > button {{
        background: linear-gradient(45deg, {colors['primary']}, {colors['secondary']});
        color: {'#ffffff' if current_theme == 'light' else '#000000'};
        border: none;
        border-radius: 25px;
        padding: 0.5rem 1.5rem;
        font-weight: bold;
        transition: all 0.3s ease;
        font-size: 1rem;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px {colors['primary']}40;
    }}
    
    /* Compact action buttons */
    .element-container:has(button[kind="secondary"]) {{
        margin: 0 !important;
        padding: 0 !important;
    }}
    
    [data-testid="column"] button {{
        font-size: 0.75rem !important;
        padding: 0.15rem 0.3rem !important;
        min-height: 1.5rem !important;
        height: 1.5rem !important;
    }}
    
    [data-testid="stPopover"] {{
        font-size: 0.75rem !important;
    }}
    
    [data-testid="stSidebar"] {{
        background: {'linear-gradient(180deg, rgba(255, 255, 255, 0.95), rgba(240, 240, 240, 0.95))' if current_theme == 'light' else 'linear-gradient(180deg, rgba(0, 0, 0, 0.4), rgba(0, 0, 0, 0.6))'};
        border-right: 3px solid {colors['primary']}50;
        box-shadow: 0 0 30px {colors['primary']}20;
        backdrop-filter: blur(10px);
    }}
    
    [data-testid="stSidebar"] * {{
        color: {colors['text']} !important;
    }}
    
    .stFileUploader > div > div {{
        background: {'rgba(255, 255, 255, 0.6)' if current_theme == 'light' else 'rgba(0, 0, 0, 0.3)'};
        border: 2px solid {colors['primary']}30;
        border-radius: 10px;
        color: {colors['text']};
    }}
    
    .stFileUploader > div > div:hover {{
        border-color: {colors['primary']};
        box-shadow: 0 0 15px {colors['primary']}40;
    }}
    
    .stFileUploader small {{
        display: none !important;
    }}
    
    .control-panel-header {{
        background: linear-gradient(45deg, {colors['primary']}, {colors['secondary']});
        background-size: 200%% 200%%;
        animation: gradientShift 4s ease infinite;
        color: {'#ffffff' if current_theme == 'light' else '#000000'};
        padding: 1rem;
        border-radius: 15px;
        margin-bottom: 1rem;
        text-align: center;
        font-weight: bold;
        font-size: 1.2rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        box-shadow: 0 4px 15px {colors['primary']}30;
    }}
    
    .stSelectbox > div > div {{
        background: {'rgba(255, 255, 255, 0.8)' if current_theme == 'light' else 'rgba(0, 0, 0, 0.4)'};
        border: 2px solid {colors['primary']}30;
        border-radius: 10px;
        color: {colors['text']};
    }}
    
    .stSelectbox > div > div:focus-within {{
        border-color: {colors['primary']};
        box-shadow: 0 0 15px {colors['primary']}40;
    }}
    
    .stats-section {{
        background: rgba(0, 0, 0, 0.3);
        border: 1px solid {colors['primary']}20;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        box-shadow: 0 2px 10px {colors['primary']}10;
    }}
    
    .status-indicator {{
        display: flex;
        align-items: center;
        padding: 0.5rem;
        background: {colors['primary']}10;
        border-radius: 8px;
        border: 1px solid {colors['primary']}30;
        margin: 0.5rem 0;
    }}
    
    .status-dot {{
        width: 12px;
        height: 12px;
        background: {colors['primary']};
        border-radius: 50%;
        margin-right: 10px;
        animation: pulse 2s infinite;
        box-shadow: 0 0 10px {colors['primary']}60;
    }}
    
    @keyframes pulse {{
        0%% {{ opacity: 1; transform: scale(1); }}
        50%% {{ opacity: 0.5; transform: scale(1.2); }}
        100%% {{ opacity: 1; transform: scale(1); }}
    }}
</style>
""", unsafe_allow_html=True)

# Header section
st.markdown("""
<div class="title-container">
    <div class="main-title">⚡ ShadowGRID</div>
    <div class="subtitle">🤖 Advanced AI Assistant powered by Ollama</div>
    <div class="subtitle">Developed by Kavya Gupta</div>
</div>
""", unsafe_allow_html=True)

# Sidebar with controls and info
with st.sidebar:
    st.markdown("""
    <div class="control-panel-header">
        🎛️ CONTROL PANEL
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🤖 AI Model Selection")
    model = st.selectbox(
        "Select AI Model",
        ["llama3.2:3b", "llama3.2:1b", "llama2", "codellama", "mistral", "neural-chat"],
        index=0,
        help="Choose your preferred AI model for responses"
    )
    
    if model == "llama3.2:3b":
        st.info("🚀 **Llama 3.2 3B** - Latest model with enhanced capabilities")
    elif model == "llama3.2:1b":
        st.info("⚡ **Llama 3.2 1B** - Fast and efficient")
    elif model == "llama2":
        st.info("🦙 **Llama 2** - Reliable and stable")
    elif model == "codellama":
        st.info("💻 **CodeLlama** - Specialized for coding")
    elif model == "mistral":
        st.info("🌪️ **Mistral** - High performance")
    else:
        st.info("🧠 **Neural Chat** - Conversational AI")
    
    st.markdown("---")
    
    st.markdown("""
    <div class="stats-section">
        <h4 style="color: #00ffff; margin-bottom: 1rem;">📊 Session Stats</h4>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("**💬 Messages**")
    with col2:
        st.markdown(f"**{len(st.session_state.get('messages', []))}**")
    
    st.markdown("""
    <div class="status-indicator">
        <div class="status-dot"></div>
        <span style="color: #00ffff; font-weight: bold;">Ollama Connected</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 📎 File Upload")
    uploaded_file = st.file_uploader(
        "Upload a file",
        type=['txt', 'pdf', 'docx', 'png', 'jpg', 'jpeg', 'csv', 'json'],
        help="Upload files to analyze or discuss with ShadowGRID"
    )
    
    if uploaded_file is not None:
        st.success(f"📄 **{uploaded_file.name}** uploaded successfully!")
        st.info(f"📊 **Size:** {uploaded_file.size} bytes")
        st.info(f"📝 **Type:** {uploaded_file.type}")
        
        st.session_state["uploaded_file"] = uploaded_file
        
        if st.button("🔍 Analyze File", use_container_width=True):
            if uploaded_file.type.startswith('text/'):
                file_content = str(uploaded_file.read(), "utf-8")
                analysis_prompt = f"Please analyze this file content:\n\n{file_content[:2000]}..."
                st.session_state["file_analysis"] = analysis_prompt
                st.success("File content ready for analysis!")
            else:
                st.info("📄 File uploaded. You can now ask ShadowGRID to analyze it!")
    
    st.markdown("---")
    
    st.markdown("### 🎤 Voice Input")
    
    st.markdown("""
    <div style="background: rgba(0,255,255,0.1); padding: 15px; border-radius: 10px; border: 2px solid rgba(0,255,255,0.3);">
        <p style="color: #00ffff; margin: 0 0 10px 0;"><strong>How to use voice:</strong></p>
        <ol style="color: #00ffff; margin: 0; padding-left: 20px;">
            <li>Click "🎙️ Start Voice Input"</li>
            <li>Allow microphone access when prompted</li>
            <li>Speak clearly into your microphone</li>
            <li>Recording stops after 3 seconds of silence</li>
            <li>Copy the text and click "Send"</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    if "voice_transcript" not in st.session_state:
        st.session_state.voice_transcript = ""
    
    voice_text_input = st.text_area(
        "Voice Transcript",
        value=st.session_state.voice_transcript,
        height=100,
        placeholder="Click 'Start Voice Input' to record, or type here manually...",
        key="voice_input_area",
        label_visibility="collapsed"
    )
    
    if voice_text_input != st.session_state.voice_transcript:
        st.session_state.voice_transcript = voice_text_input
    
    voice_col1, voice_col2 = st.columns([1, 1])
    
    with voice_col1:
        start_recording = st.button("🎙️ Start Voice Input", use_container_width=True, type="primary")
    
    with voice_col2:
        send_voice = st.button("📤 Send", use_container_width=True)
    
    if start_recording:
        st.markdown("""
        <div style="padding: 15px; text-align: center; background: rgba(255,0,0,0.15); border: 2px solid rgba(255,0,0,0.5); border-radius: 10px; margin: 10px 0;">
            <p style="color: #ff0000; font-size: 1.2rem; margin: 5px 0;">🔴 RECORDING</p>
            <p style="color: #ff0000; opacity: 0.8; margin: 5px 0; font-size: 0.9rem;">Speak now...</p>
        </div>
        """, unsafe_allow_html=True)
        
        voice_result = st.components.v1.html("""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {
                    margin: 0;
                    padding: 10px;
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                    background: transparent;
                }
                #status {
                    padding: 12px;
                    margin: 8px 0;
                    border-radius: 8px;
                    text-align: center;
                    font-weight: 500;
                }
                .listening { background: #fff3cd; color: #856404; border: 2px solid #ffc107; }
                .success { background: #d4edda; color: #155724; border: 2px solid #28a745; }
                .error { background: #f8d7da; color: #721c24; border: 2px solid #dc3545; }
                #transcript {
                    margin: 10px 0;
                    padding: 12px;
                    background: #f8f9fa;
                    border: 2px solid #dee2e6;
                    border-radius: 8px;
                    min-height: 50px;
                    font-size: 14px;
                    line-height: 1.5;
                }
                .pulse {
                    animation: pulse 1.5s ease-in-out infinite;
                }
                @keyframes pulse {
                    0%, 100% { opacity: 1; }
                    50% { opacity: 0.5; }
                }
                .copy-btn {
                    background: linear-gradient(45deg, #00ffff, #ff00ff);
                    color: #000;
                    border: none;
                    padding: 8px 16px;
                    border-radius: 5px;
                    font-weight: bold;
                    cursor: pointer;
                    margin-top: 10px;
                }
                .copy-btn:hover {
                    transform: scale(1.05);
                }
            </style>
        </head>
        <body>
            <div id="status" class="listening pulse">🎤 Initializing microphone...</div>
            <div id="transcript"></div>
            <button id="copyBtn" class="copy-btn" style="display:none;">📋 Copy to Clipboard</button>
            
            <script>
            (function() {
                const statusDiv = document.getElementById('status');
                const transcriptDiv = document.getElementById('transcript');
                const copyBtn = document.getElementById('copyBtn');
                
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                
                if (!SpeechRecognition) {
                    statusDiv.className = 'error';
                    statusDiv.innerHTML = '❌ Speech recognition not supported.<br><small>Please use Chrome, Edge, or Safari.</small>';
                    return;
                }
                
                const recognition = new SpeechRecognition();
                recognition.lang = 'en-US';
                recognition.interimResults = true;
                recognition.continuous = true;
                recognition.maxAlternatives = 1;
                
                let finalTranscript = '';
                let silenceTimer = null;
                
                recognition.onstart = function() {
                    statusDiv.className = 'listening pulse';
                    statusDiv.innerHTML = '🎤 Listening... Speak now!';
                };
                
                recognition.onresult = function(event) {
                    let interimTranscript = '';
                    
                    if (silenceTimer) {
                        clearTimeout(silenceTimer);
                    }
                    
                    for (let i = event.resultIndex; i < event.results.length; i++) {
                        const transcript = event.results[i][0].transcript;
                        if (event.results[i].isFinal) {
                            finalTranscript += transcript + ' ';
                        } else {
                            interimTranscript = transcript;
                        }
                    }
                    
                    transcriptDiv.innerHTML = 
                        '<strong>📝 Captured:</strong> ' + finalTranscript + 
                        '<br><em style="opacity: 0.7; color: #666;">' + interimTranscript + '</em>';
                    
                    silenceTimer = setTimeout(() => {
                        recognition.stop();
                    }, 3000);
                };
                
                recognition.onerror = function(event) {
                    statusDiv.className = 'error';
                    let errorMsg = '❌ Error: ';
                    
                    switch(event.error) {
                        case 'not-allowed':
                            errorMsg += 'Microphone access denied.<br><small>Please allow microphone access in your browser settings.</small>';
                            break;
                        case 'no-speech':
                            errorMsg += 'No speech detected.<br><small>Please try again and speak clearly.</small>';
                            break;
                        case 'audio-capture':
                            errorMsg += 'No microphone found.<br><small>Please check your device settings.</small>';
                            break;
                        case 'network':
                            errorMsg += 'Network error.<br><small>Please check your internet connection.</small>';
                            break;
                        default:
                            errorMsg += event.error;
                    }
                    
                    statusDiv.innerHTML = errorMsg;
                };
                
                recognition.onend = function() {
                    if (finalTranscript.trim()) {
                        statusDiv.className = 'success';
                        statusDiv.innerHTML = '✅ Recording complete!<br><small>Copy the text below and paste it in the input box above.</small>';
                        transcriptDiv.innerHTML = '<strong>✅ Final transcript:</strong><br><div style="padding:8px; background:#fff; border:1px solid #ddd; border-radius:4px; margin-top:8px; user-select: all;">' + finalTranscript.trim() + '</div>';
                        copyBtn.style.display = 'block';
                        
                        copyBtn.onclick = function() {
                            navigator.clipboard.writeText(finalTranscript.trim()).then(() => {
                                copyBtn.innerHTML = '✅ Copied!';
                                setTimeout(() => {
                                    copyBtn.innerHTML = '📋 Copy to Clipboard';
                                }, 2000);
                            });
                        };
                    } else {
                        statusDiv.className = 'error';
                        statusDiv.innerHTML = '❌ No speech detected. Please try again.';
                    }
                };
                
                try {
                    recognition.start();
                } catch (error) {
                    statusDiv.className = 'error';
                    statusDiv.innerHTML = '❌ Failed to start: ' + error.message;
                }
            })();
            </script>
        </body>
        </html>
        """, height=250)
    
    if send_voice:
        if st.session_state.voice_transcript.strip():
            st.session_state["pending_voice_input"] = st.session_state.voice_transcript.strip()
            st.session_state.voice_transcript = ""
            st.rerun()
        else:
            st.warning("⚠️ Please record or type something first!")
    
    st.markdown("---")
    
    st.markdown("### 🛠️ Actions")
    
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state["messages"] = []
        st.session_state["uploaded_file"] = None
        st.session_state["file_analysis"] = None
        st.session_state["message_reactions"] = {}
        st.success("Chat history cleared!")
        st.rerun()
    
    if st.button("📥 Export Chat", use_container_width=True):
        if st.session_state.get("messages"):
            chat_text = "\n\n".join([
                f"[{msg.get('timestamp', 'N/A')}] {'User' if msg['role'] == 'user' else 'ShadowGRID'}: {msg['content']}" 
                for msg in st.session_state["messages"]
            ])
            st.download_button(
                label="💾 Download Chat History",
                data=chat_text,
                file_name=f"shadowgrid_chat_{time.strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                use_container_width=True
            )
        else:
            st.warning("No chat history to export!")
    
    st.markdown("---")
    
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.8rem; margin-top: 1rem;">
        <p>⚡ ShadowGRID v1.0</p>
        <p>Powered by Ollama</p>
    </div>
    """, unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "theme" not in st.session_state:
    st.session_state["theme"] = "dark"

if "color_scheme" not in st.session_state:
    st.session_state["color_scheme"] = "cyberpunk"

if "background_animation" not in st.session_state:
    st.session_state["background_animation"] = "particles"

if "message_reactions" not in st.session_state:
    st.session_state["message_reactions"] = {}

if "editing_message" not in st.session_state:
    st.session_state["editing_message"] = None

# Function to get AI response
def get_ai_response(prompt, model_name):
    try:
        system_context = """You are ShadowGRID, a helpful and concise AI assistant. 

Instructions:
- Keep responses brief and to the point (2-4 sentences for simple queries)
- Only provide detailed explanations when specifically asked
- Use proper formatting with line breaks for lists or options
- Be conversational but not overly wordy
- Don't over-explain or give unnecessary options unless requested
- For emotional support, be empathetic but concise

Respond naturally to: """
        
        full_prompt = system_context + prompt
        
        payload = {
            "model": model_name,
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "top_k": 40
            }
        }
        
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=payload,
            timeout=60
        )

        if response.status_code != 200:
            return f"⚠️ API Error: {response.status_code} - {response.text}"
        
        data = response.json()
        return data.get("response", "🤔 I'm not sure how to respond to that.")

    except requests.exceptions.ConnectionError:
        return "🔌 **Connection Error:** Unable to connect to Ollama. Please ensure Ollama is running on localhost:11434"
    except requests.exceptions.Timeout:
        return "⏰ **Timeout Error:** The request took too long. Please try again with a shorter message."
    except requests.exceptions.RequestException as e:
        return f"⚠️ **Request Error:** {str(e)}"
    except Exception as e:
        return f"❌ **Unexpected Error:** {str(e)}"

# Chat container
chat_container = st.container()

with chat_container:
    if st.session_state["messages"]:
        for i, msg in enumerate(st.session_state["messages"]):
            timestamp = msg.get('timestamp', datetime.now().strftime('%I:%M %p'))
            
            if msg["role"] == "user":
                # USER MESSAGE
                if st.session_state.editing_message == i:
                    # EDIT MODE
                    st.markdown(f"**🙋 You** • {timestamp}")
                    edited_text = st.text_area(
                        "Edit message",
                        value=msg['content'],
                        key=f"edit_{i}",
                        label_visibility="collapsed",
                        height=100
                    )
                    
                    col1, col2 = st.columns([1, 1])
                    with col1:
                        if st.button("💾 Save Edit", key=f"save_{i}", use_container_width=True):
                            st.session_state.messages[i]['content'] = edited_text
                            st.session_state.messages[i]['edited'] = True
                            st.session_state.messages[i]['timestamp'] = datetime.now().strftime('%I:%M %p')
                            st.session_state.editing_message = None
                            st.rerun()
                    with col2:
                        if st.button("❌ Cancel", key=f"cancel_{i}", use_container_width=True):
                            st.session_state.editing_message = None
                            st.rerun()
                else:
                    # DISPLAY MODE
                    edited_badge = " ✏️ *edited*" if msg.get('edited', False) else ""
                    st.markdown(f"**🙋 You** • {timestamp}{edited_badge}")
                    
                    st.markdown(f"""
                    <div class="user-message">
                        {msg['content']}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Compact action buttons below message - aligned right
                    st.markdown("""
                    <div style="text-align: right; margin-top: -8px; margin-bottom: 8px;">
                    </div>
                    """, unsafe_allow_html=True)
                    
                    col_space, col_actions = st.columns([4.5, 1.5])
                    with col_actions:
                        subcol1, subcol2 = st.columns(2)
                        with subcol1:
                            if st.button("📋", key=f"copy_user_{i}", help="Copy", use_container_width=True):
                                st.code(msg['content'], language=None)
                                st.toast("✅ Copied!")
                        with subcol2:
                            if st.button("✏️", key=f"edit_user_{i}", help="Edit", use_container_width=True):
                                st.session_state.editing_message = i
                                st.rerun()
                
                st.markdown("")
            
            else:
                # BOT MESSAGE
                st.markdown(f"**🤖 ShadowGRID** • {timestamp}")
                
                st.markdown(f"""
                <div class="bot-message">
                    {msg['content']}
                </div>
                """, unsafe_allow_html=True)
                
                # Compact action buttons below message - aligned left
                st.markdown("""
                <div style="margin-top: -8px; margin-bottom: 8px;">
                </div>
                """, unsafe_allow_html=True)
                
                col_actions, col_space = st.columns([1.5, 4.5])
                with col_actions:
                    subcol1, subcol2, subcol3 = st.columns(3)
                    with subcol1:
                        with st.popover("😊", help="React", use_container_width=True):
                            reactions = ['👍', '👎', '❤️', '😂']
                            for reaction in reactions:
                                key = f"{i}_{reaction}"
                                count = st.session_state.message_reactions.get(key, 0)
                                label = f"{reaction} {count}" if count > 0 else reaction
                                if st.button(label, key=f"react_{i}_{reaction}", use_container_width=True):
                                    st.session_state.message_reactions[key] = count + 1
                                    st.rerun()
                    
                    with subcol2:
                        if st.button("📋", key=f"copy_bot_{i}", help="Copy", use_container_width=True):
                            st.code(msg['content'], language=None)
                            st.toast("✅ Copied!")
                    
                    with subcol3:
                        if st.button("🔄", key=f"regen_{i}", help="Regenerate", use_container_width=True):
                            with st.spinner("..."):
                                user_msg_index = i - 1
                                if user_msg_index >= 0 and st.session_state.messages[user_msg_index]['role'] == 'user':
                                    user_prompt = st.session_state.messages[user_msg_index]['content']
                                    new_response = get_ai_response(user_prompt, model)
                                    st.session_state.messages[i]['content'] = new_response
                                    st.session_state.messages[i]['timestamp'] = datetime.now().strftime('%I:%M %p')
                                    st.rerun()
                                else:
                                    st.toast("❌ Error")
                
                st.markdown("")
    else:
        st.markdown("""
        <div style="text-align: center; padding: 2rem; color: #e0e0e0;">
            <h3>⚡ Embrace the Power of ShadowGRID!</h3>
            <p>Unleash the full potential of AI. Ask me anything!</p>
        </div>
        """, unsafe_allow_html=True)

# Handle file analysis if available
if st.session_state.get("file_analysis"):
    st.info("📄 **File content ready for analysis!** You can ask questions about the uploaded file.")
    if st.button("🗑️ Clear File Analysis"):
        st.session_state["file_analysis"] = None
        st.rerun()

# Handle pending voice input
if "pending_voice_input" in st.session_state and st.session_state.get("pending_voice_input"):
    user_input = st.session_state.pending_voice_input
    del st.session_state.pending_voice_input
else:
    user_input = st.chat_input("Type your message here...")

if user_input:
    # Add user message to chat with timestamp
    st.session_state["messages"].append({
        "role": "user",
        "content": user_input,
        "timestamp": datetime.now().strftime('%I:%M %p'),
        "edited": False
    })
    
    # Display user message immediately
    st.markdown(f"""
    <div class="user-message">
        {user_input}
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("ShadowGRID is thinking..."):
        # Prepare prompt with file analysis if available
        prompt = user_input
        if st.session_state.get("file_analysis"):
            prompt = f"{st.session_state['file_analysis']}\n\nUser question: {user_input}"
        
        # Get AI response
        full_reply = get_ai_response(prompt, model)

    # Display bot response
    st.markdown(f"""
    <div class="bot-message">
        {full_reply}
    </div>
    """, unsafe_allow_html=True)

    # Add response to chat history with timestamp
    st.session_state["messages"].append({
        "role": "assistant",
        "content": full_reply,
        "timestamp": datetime.now().strftime('%I:%M %p')
    })
    
    time.sleep(0.5)
    st.rerun()