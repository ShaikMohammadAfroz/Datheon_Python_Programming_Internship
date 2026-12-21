import json
import re
from pathlib import Path

FAQ_FILE = Path(__file__).parent / "sample_faq.json"

INTENT_PATTERNS = {
    "exit": r"\b(bye|exit|quit|goodbye|see ya)\b",
    "hours": r"\b(hours?|open|time|operation|schedule|timing)\b",
    "submit": r"\b(submit|upload|github|repo|repository|project)\b",
    "certificate": r"\b(certificate|cert|credential|review|when.*receive)\b",
}

def load_faq_data(filepath: Path) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def normalize(text: str) -> str:
    return re.sub(r"[^\w\s]", "", text.lower().strip())

def get_response(user_input: str, data: dict) -> tuple[str, str]:
    """Return (response_text, next_state)."""
    cleaned = normalize(user_input)
    if not cleaned:
        return "Please type a question or 'exit' to quit.", "listening"

    if re.search(INTENT_PATTERNS["exit"], cleaned):
        return "Goodbye! Best of luck with your internship.", "exit"

    if any(re.search(rf"\b{re.escape(g)}\b", cleaned) for g in data["greetings"]):
        return "Hello! How can I help you with your internship, hours, or certificates?", "listening"

    intent_to_faq = {"hours": 0, "submit": 1, "certificate": 2}
    for intent, pattern in INTENT_PATTERNS.items():
        if intent in intent_to_faq and re.search(pattern, cleaned):
            return data["faqs"][intent_to_faq[intent]]["answer"], "listening"

    return (
        "I'm not sure I understood that. You can ask about:\n"
        "  - Hours of operation\n"
        "  - How to submit your internship project\n"
        "  - When you will receive your certificate\n"
        "Or type 'bye' / 'exit' to quit.",
        "listening",
    )

def run_chatbot():
    try:
        faq_data = load_faq_data(FAQ_FILE)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error loading '{FAQ_FILE.name}': {e}")
        return

    print("Assistant: Hi! I'm your support assistant. Ask a question or type 'exit' to quit.\n")
    state = "greeting"

    while state != "exit":
        user_input = input("You: ")
        reply, state = get_response(user_input, faq_data)
        print(f"Assistant: {reply}\n")

if __name__ == "__main__":
    run_chatbot()