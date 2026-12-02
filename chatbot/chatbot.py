import json
import re
from pathlib import Path


def load_faq_data(file_path: str) -> dict:
    """JSON file se greetings aur FAQs load karta hai with error handling."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"FAQ file nahi mili: {path}")

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    greetings = [g.strip().lower() for g in data.get("greetings", [])]
    faqs = data.get("faqs", [])
    return {"greetings": greetings, "faqs": faqs}


def normalize_text(text: str) -> str:
    """Input ko lowercase, extra spaces remove aur clean form mein lata hai."""
    return re.sub(r"\s+", " ", text.strip().lower())


def match_greeting(clean_text: str, greetings: list[str]) -> bool:
    """Check karta hai ke user ne greet kiya hai ya nahi."""
    words = set(re.findall(r"[a-z]+", clean_text))
    for g in greetings:
        if " " in g:
            if re.search(rf"\b{re.escape(g)}\b", clean_text):
                return True
        else:
            if g in words:
                return True
    return False


def find_matching_faqs(clean_text: str, faqs: list[dict]) -> list[dict]:
    """Keywords aur regex patterns ke zariye matching FAQs dhoondhta hai."""
    # Topic keywords jo user ke sawal se match kiye ja sakte hain
    intent_rules = [
        {
            "topic": "hours",
            "pattern": r"\b(hour|hours|time|timing|timings|open|close|schedule|operate)\b",
            "question_match": r"hour|operation",
        },
        {
            "topic": "submit",
            "pattern": r"\b(submit|submission|github|repo|repository|upload|workspace|turn in)\b",
            "question_match": r"submit|internship project",
        },
        {
            "topic": "certificate",
            "pattern": r"\b(certificate|cert|issue|issued|review|completion)\b",
            "question_match": r"certificate",
        },
    ]

    matched_items = []
    seen_answers = set()

    for rule in intent_rules:
        if re.search(rule["pattern"], clean_text):
            for faq in faqs:
                q_lower = faq.get("question", "").lower()
                ans = faq.get("answer", "")
                if re.search(rule["question_match"], q_lower) and ans not in seen_answers:
                    matched_items.append(faq)
                    seen_answers.add(ans)

    return matched_items


def run_chatbot(faq_file: str = "sample_faq.json") -> None:
    """Terminal assistant ka main conversational loop chalata hai."""
    try:
        knowledge = load_faq_data(faq_file)
    except (FileNotFoundError, json.JSONDecodeError, OSError) as exc:
        print(f"Error: FAQ dataset load nahi ho saka ({exc}).")
        return

    greetings = knowledge["greetings"]
    faqs = knowledge["faqs"]
    state = "greeting"
    exit_commands = {"bye", "exit", "quit"}

    print("=== Assistant Ready! (Exit ke liye 'bye', 'exit', ya 'quit' likhein) ===")

    while True:
        try:
            raw_input = input("\nYou: ")
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Alvida! Aap ka din acha guzre.")
            break

        clean = normalize_text(raw_input)

        if not clean:
            print("Bot: Kripya koi sawal ya message likhein.")
            continue

        # Exit command check
        if clean in exit_commands or re.search(r"\b(bye|exit|quit)\b", clean):
            state = "exit"
            print("Bot: Shukriya! Agar mazeed madad chahiye to zaroor aayein. Alvida!")
            break

        is_greet = match_greeting(clean, greetings)
        matched_faqs = find_matching_faqs(clean, faqs)

        # Conversational state transition: greeting -> intent identification -> resolution
        if is_greet and not matched_faqs:
            state = "intent_identification"
            print("Bot: Hello! Main aap ki business hours, project submission, ya certificate ke baray mein madad kar sakta hoon.")
            continue

        if matched_faqs:
            state = "resolution"
            prefix = "Bot: Hello! " if is_greet else "Bot: "
            if len(matched_faqs) > 1:
                print(f"{prefix}Mujhe aap ke sawal mein ek se zyada topics mile hain:")
                for idx, item in enumerate(matched_faqs, start=1):
                    print(f"  {idx}. {item['question']} -> {item['answer']}")
            else:
                item = matched_faqs[0]
                print(f"{prefix}{item['answer']}")
            state = "intent_identification"
        else:
            # Low confidence fallback
            state = "intent_identification"
            print(
                "Bot: Maaf kijiye, mujhe aap ka sawal poori tarah samajh nahi aaya. "
                "Aap hours of operation, project submission, ya certificate ke baray mein pooch sakte hain."
            )


if __name__ == "__main__":
    run_chatbot()