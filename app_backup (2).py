import streamlit as st
from groq import Groq
import subprocess
import tempfile
import os

st.set_page_config(page_title="Mera AI System", page_icon="🦙", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

* {font-family: 'Poppins', sans-serif;}

.stApp {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    color: white;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #e94560 0%, #0f3460 100%) !important;
    border-right: 2px solid #e94560;
}

section[data-testid="stSidebar"] * {color: white !important;}

.user-msg {
    background: linear-gradient(135deg, #e94560, #c23152);
    color: white;
    padding: 12px 18px;
    border-radius: 20px 20px 5px 20px;
    margin: 8px 0;
    display: inline-block;
    float: right;
    clear: both;
    max-width: 80%;
    box-shadow: 0 4px 15px rgba(233,69,96,0.4);
    animation: fadeIn 0.3s ease;
}

.ai-msg {
    background: linear-gradient(135deg, #0f3460, #16213e);
    color: white;
    padding: 12px 18px;
    border-radius: 20px 20px 20px 5px;
    margin: 8px 0;
    display: inline-block;
    float: left;
    clear: both;
    max-width: 80%;
    border: 1px solid #e94560;
    box-shadow: 0 4px 15px rgba(15,52,96,0.4);
    animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}

.code-output {
    background: #000;
    color: #00ff88;
    padding: 15px;
    border-radius: 10px;
    font-family: monospace;
    white-space: pre;
    border: 1px solid #00ff88;
    box-shadow: 0 0 20px rgba(0,255,136,0.2);
}

h1 {
    background: linear-gradient(135deg, #e94560, #f5a623);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 700 !important;
    font-size: 2.5em !important;
}

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(255,255,255,0.1) !important;
    color: white !important;
    border: 2px solid #e94560 !important;
    border-radius: 15px !important;
}

.stButton > button {
    background: linear-gradient(135deg, #e94560, #f5a623) !important;
    color: white !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 10px 30px !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 15px rgba(233,69,96,0.4) !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(233,69,96,0.6) !important;
}

.stSelectbox > div > div {
    background: rgba(255,255,255,0.1) !important;
    color: white !important;
    border: 2px solid #e94560 !important;
    border-radius: 10px !important;
}

.stChatInput > div {
    background: rgba(255,255,255,0.1) !important;
    border: 2px solid #e94560 !important;
    border-radius: 25px !important;
}

div[data-testid="stChatInput"] textarea {
    color: white !important;
}

.title-box {
    background: linear-gradient(135deg, rgba(233,69,96,0.2), rgba(15,52,96,0.2));
    border: 2px solid #e94560;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 20px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

client = Groq(api_key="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")

with st.sidebar:
    st.markdown("# ⚙️ Settings")
    st.markdown("---")
    mode = st.selectbox("🎯 Mode Chuniye:", [
        "💬 Chat (Llama 3)",
        "🐍 Python Code",
        "☕ Java Code",
        "💻 C++ Code",
        "🌐 HTML Preview"
    ])
    model = st.selectbox("🤖 Model:", [
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
        "mixtral-8x7b-32768"
    ])
    st.markdown("---")
    st.markdown("**🟢 Status:** Online")
    st.markdown("**⚡ Speed:** Ultra Fast")
    st.markdown("**🦙 AI:** Llama 3")
    st.markdown("---")
    if st.button("🗑️ Chat Clear"):
        st.session_state.messages = []
        st.rerun()

if mode == "💬 Chat (Llama 3)":
    st.markdown('<div class="title-box"><h1>🦙 Mera Apna Llama 3 Chat</h1></div>', unsafe_allow_html=True)

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": "You are a helpful assistant. Answer in the same language as the user. If user speaks Hindi, reply in Hindi."}
        ]

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f'<div class="user-msg">👤 {msg["content"]}</div><div style="clear:both"></div>', unsafe_allow_html=True)
        elif msg["role"] == "assistant":
            st.markdown(f'<div class="ai-msg">🦙 {msg["content"]}</div><div style="clear:both"></div>', unsafe_allow_html=True)

    if prompt := st.chat_input("✨ Apna sawal likhein..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.markdown(f'<div class="user-msg">👤 {prompt}</div><div style="clear:both"></div>', unsafe_allow_html=True)
        with st.spinner("🦙 Llama 3 soch raha hai..."):
            response = client.chat.completions.create(
                model=model,
                messages=st.session_state.messages,
                max_tokens=1024
            )
            answer = response.choices[0].message.content
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.markdown(f'<div class="ai-msg">🦙 {answer}</div><div style="clear:both"></div>', unsafe_allow_html=True)

elif mode == "🐍 Python Code":
    st.markdown('<div class="title-box"><h1>🐍 Python Code Editor</h1></div>', unsafe_allow_html=True)
    code = st.text_area("Code likhein:", height=300, placeholder="print('Hello World!')")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("▶️ Chalao"):
            if code:
                with st.spinner("⚙️ Running..."):
                    try:
                        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                            f.write(code)
                            fname = f.name
                        result = subprocess.run(['python3', fname], capture_output=True, text=True, timeout=30)
                        os.unlink(fname)
                        if result.stdout:
                            st.markdown(f'<div class="code-output">✅ Output:\n{result.stdout}</div>', unsafe_allow_html=True)
                        if result.stderr:
                            st.error(f"❌ Error: {result.stderr}")
                    except Exception as e:
                        st.error(f"Error: {e}")
    with col2:
        if st.button("🤖 AI se Fix Karao"):
            if code:
                with st.spinner("🦙 AI fix kar raha hai..."):
                    fix = client.chat.completions.create(
                        model=model,
                        messages=[{"role": "user", "content": f"Fix this Python code and explain in Hindi:\n{code}"}]
                    )
                    st.markdown(f'<div class="ai-msg">🦙 {fix.choices[0].message.content}</div>', unsafe_allow_html=True)

elif mode == "☕ Java Code":
    st.markdown('<div class="title-box"><h1>☕ Java Code Editor</h1></div>', unsafe_allow_html=True)
    code = st.text_area("Code likhein:", height=300, placeholder='public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello World!");\n    }\n}')
    if st.button("▶️ Chalao"):
        if code:
            with st.spinner("⚙️ Compiling..."):
                try:
                    with tempfile.NamedTemporaryFile(mode='w', suffix='.java', delete=False, dir='/tmp') as f:
                        f.write(code)
                        fname = f.name
                    compile_result = subprocess.run(['javac', fname], capture_output=True, text=True)
                    if compile_result.returncode == 0:
                        run_result = subprocess.run(['java', '-cp', '/tmp', 'Main'], capture_output=True, text=True, timeout=30)
                        st.markdown(f'<div class="code-output">✅ Output:\n{run_result.stdout}</div>', unsafe_allow_html=True)
                    else:
                        st.error(f"❌ Error: {compile_result.stderr}")
                except Exception as e:
                    st.error(f"Error: {e}")

elif mode == "💻 C++ Code":
    st.markdown('<div class="title-box"><h1>💻 C++ Code Editor</h1></div>', unsafe_allow_html=True)
    code = st.text_area("Code likhein:", height=300, placeholder="#include<iostream>\nusing namespace std;\nint main(){\n    cout<<\"Hello World!\"<<endl;\n    return 0;\n}")
    if st.button("▶️ Chalao"):
        if code:
            with st.spinner("⚙️ Compiling..."):
                try:
                    with tempfile.NamedTemporaryFile(mode='w', suffix='.cpp', delete=False) as f:
                        f.write(code)
                        fname = f.name
                    out_name = fname.replace('.cpp', '')
                    compile_result = subprocess.run(['g++', fname, '-o', out_name], capture_output=True, text=True)
                    if compile_result.returncode == 0:
                        run_result = subprocess.run([out_name], capture_output=True, text=True, timeout=30)
                        st.markdown(f'<div class="code-output">✅ Output:\n{run_result.stdout}</div>', unsafe_allow_html=True)
                    else:
                        st.error(f"❌ Error: {compile_result.stderr}")
                except Exception as e:
                    st.error(f"Error: {e}")

elif mode == "🌐 HTML Preview":
    st.markdown('<div class="title-box"><h1>🌐 HTML Editor</h1></div>', unsafe_allow_html=True)
    code = st.text_area("HTML likhein:", height=300, placeholder="<h1>Hello World!</h1>")
    if st.button("👁️ Preview Dekho"):
        if code:
            st.components.v1.html(code, height=400, scrolling=True)
