import streamlit as st
import pandas as pd
import time
from recommendations import analyze_and_reply
from database import init_db, save_entry, fetch_history

# --- CONFIG ---
st.set_page_config(page_title="Rant AI", page_icon="⚪", layout="wide")
init_db()

# --- CSS (CLEANEST POSSIBLE UI) ---
st.markdown("""
<style>
    /* 1. HIDE ALL DEFAULT STREAMLIT ELEMENTS */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* 2. REMOVE TOP PADDING (PUSH CONTENT UP) */
    .block-container {
        padding-top: 1rem;
        max_width: 900px;
        margin: auto;
    }
    
    /* 3. GHOST MODE: HIDE AVATAR ICONS */
    [data-testid="stChatMessageAvatarBackground"] {
        display: none !important;
    }
    
    /* 4. TITLE STYLE */
    .big-font {
        font-size: 60px !important;
        font-weight: 800;
        color: #222;
        margin-bottom: 10px;
        margin-top: 0px;
    }
    
    /* 5. METADATA BADGE STYLE */
    .meta-tag {
        font-size: 11px;
        color: #999;
        font-family: monospace;
        margin-top: 5px;
    }
</style>
""", unsafe_allow_html=True)

# --- HEADER (Title Only) ---
st.markdown('<p class="big-font">RANT AI.</p>', unsafe_allow_html=True)

# --- SESSION STATE ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- TABS LAYOUT ---
tab_chat, tab_data = st.tabs(["Chat Space", "My Data"])

# ==========================================
# TAB 1: CHAT SPACE
# ==========================================
with tab_chat:
    
    # 1. Empty State Greeting
    if not st.session_state.messages:
        st.markdown("### Ready when you are.")

    # 2. Display Chat Messages (Above the input)
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "meta" in message:
                st.markdown(f"<div class='meta-tag'>{message['meta']}</div>", unsafe_allow_html=True)

    # 3. Chat Input (This automatically pins to the BOTTOM)
    if prompt := st.chat_input("Write here..."):
        
        # User Message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # AI Processing
        with st.chat_message("assistant"):
            placeholder = st.empty()
            
            with st.spinner("..."):
                # Call Smart Brain
                data = analyze_and_reply(prompt)
                
                emotion = data['emotion']
                score = data['score']
                action = data['action']
                response_text = data['response']
                
                # Stream Text
                streamed = ""
                for chunk in response_text.split():
                    streamed += chunk + " "
                    time.sleep(0.04)
                    placeholder.markdown(streamed + "▌")
                
                placeholder.markdown(streamed)
                
                # Metadata
                meta_info = f"ANALYSIS: {emotion.upper()} • {score}/5"
                st.markdown(f"<div class='meta-tag'>{meta_info}</div>", unsafe_allow_html=True)
                
                # Save Data
                save_entry(prompt, score, emotion, [action])
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": streamed,
                    "meta": meta_info
                })

# ==========================================
# TAB 2: MY DATA
# ==========================================
with tab_data:
    col_graph, col_list = st.columns([2, 1])
    
    history_data = fetch_history()
    
    if history_data:
        df = pd.DataFrame(history_data, columns=['ID', 'Time', 'Text', 'Score', 'Emotion'])
        df['Time'] = pd.to_datetime(df['Time'])
        
        # Graph
        with col_graph:
            st.subheader("Mood Trend")
            st.line_chart(df, x='Time', y='Score', height=350)
        
        # List
        with col_list:
            st.subheader("Past Rants")
            
            def format_option(id):
                row = df[df['ID'] == id].iloc[0]
                return f"{row['Emotion'].upper()} ({row['Score']}/5)"

            selected_id = st.radio(
                label="Select an entry:",
                options=df['ID'].tolist(),
                format_func=format_option
            )
            
            if selected_id:
                row = df[df['ID'] == selected_id].iloc[0]
                st.divider()
                st.caption(f"{row['Time']}")
                st.markdown(f"**{row['Emotion'].upper()}**")
                st.info(f"_{row['Text']}_")
    else:
        st.info("No data yet.")