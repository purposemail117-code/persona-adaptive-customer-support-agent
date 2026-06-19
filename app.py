import os
import streamlit as st
from google import genai

API_KEY = "YOUR_GEMINI_API_KEY"

client = genai.Client(api_key=API_KEY)

def detect_persona(user_message):

    text = user_message.lower()

    if any(word in text for word in [
        "api",
        "authentication",
        "token",
        "401",
        "server",
        "configuration"
    ]):
        return "Technical Expert"

    elif any(word in text for word in [
        "angry",
        "frustrated",
        "nothing works",
        "everything",
        "urgent",
        "refund",
        "complaint"
    ]):
        return "Frustrated User"

    else:
        return "Business Executive"

documents = []

data_folder = os.path.join(
    os.path.dirname(__file__),
    "data"
)

for filename in os.listdir(data_folder):

    filepath = os.path.join(data_folder, filename)

    with open(filepath, "r", encoding="utf-8") as f:

        content = f.read()

    documents.append({
        "source": filename,
        "content": content
    })

def retrieve_document(query):

    query = query.lower()

    for doc in documents:

        content = doc["content"].lower()

        if "password" in query and "password" in content:
            return doc

        if "login" in query and "login" in content:
            return doc

        if "billing" in query and "billing" in content:
            return doc

        if "refund" in query and "billing" in content:
            return doc

        if "api" in query and "api" in content:
            return doc

    return None

def should_escalate(user_query, doc):

    query = user_query.lower()

    sensitive_words = [
        "refund",
        "billing",
        "legal",
        "lawsuit",
        "account deletion"
    ]

    if doc is None:
        return True

    if any(word in query for word in sensitive_words):
        return True

    return False

def generate_response(user_query):

    persona = detect_persona(user_query)

    doc = retrieve_document(user_query)

    if doc is None:

        return {
            "persona": persona,
            "response": "No relevant document found.",
            "source": "None"
        }

    return {
        "persona": persona,
        "response": doc["content"],
        "source": doc["source"]
    }

def chatbot(user_query):

    persona = detect_persona(user_query)

    doc = retrieve_document(user_query)

    escalated = should_escalate(user_query, doc)

    if escalated:

        return {
            "persona": persona,
            "escalated": True,
            "handoff": {
                "persona": persona,
                "issue": user_query,
                "documents_used":
                [doc["source"]] if doc else [],
                "recommendation":
                "Transfer to Human Agent"
            }
        }

    response = generate_response(user_query)

    return {
        "persona": persona,
        "escalated": False,
        "response": response["response"],
        "source": response["source"]
    }

st.title("Persona Adaptive Customer Support Agent")

user_query = st.text_input(
    "Enter your support question"
)

if user_query:

    result = chatbot(user_query)

    st.write("### Detected Persona")
    st.write(result["persona"])

    st.write("### Escalation Status")
    st.write(result["escalated"])

    if result["escalated"]:

        st.write("### Human Handoff Summary")
        st.json(result["handoff"])

    else:
        st.write("### Retrieved Response")
        st.write(result["response"])

        st.write("### Source Document")
        st.write(result["source"])