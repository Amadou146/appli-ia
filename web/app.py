import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "")

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    try:
        with st.spinner("Réflexion..."):
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={
                    "model": MODEL,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT}
                    ] + st.session_state.msgs,
                    "stream": False
                },
                timeout=300,
            )

        r.raise_for_status()

        answer = r.json()["message"]["content"]

        st.session_state.msgs.append(
            {"role": "assistant", "content": answer}
        )
        st.chat_message("assistant").write(answer)

    except requests.exceptions.ConnectionError:
        st.error("Ollama est inaccessible. Lancez docker compose start ollama.")

    except requests.exceptions.Timeout:
        st.error("Le serveur met trop de temps à répondre.")

    except requests.exceptions.HTTPError:
        if r.status_code == 404:
            st.error(f"Modèle introuvable. Lancez docker compose exec ollama ollama pull {MODEL}")
        else:
            st.error(f"Erreur du serveur : {r.status_code}")

    except (KeyError, ValueError):
        st.error("La réponse du serveur est invalide.")