import random
import re

STOPWORDS = {"the", "is", "are", "was", "were", "and", "or", "of", "in", "on", "to", "for", "with", "a", "an", "it", "this", "that", "from", "by", "as", "be", "can", "which", "their", "its", "into", "has", "have"}


def extract_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [s.strip() for s in parts if len(s.split()) >= 5]


def extract_keywords(text):
    words = re.findall(r"\b[A-Za-z][A-Za-z-]{3,}\b", text)
    return list(dict.fromkeys(w for w in words if w.lower() not in STOPWORDS))


def generate_questions(text, question_type):
    sentences = extract_sentences(text)
    all_keywords = extract_keywords(" ".join(sentences))
    questions = []
    for sentence in sentences:
        keywords = extract_keywords(sentence)
        if not keywords:
            continue
        answer = max(keywords, key=len) if question_type == "Fill in the blanks" else keywords[0]
        prompt = re.sub(rf"\b{re.escape(answer)}\b", "________", sentence, count=1, flags=re.IGNORECASE)
        if question_type == "MCQ":
            distractors = [w for w in all_keywords if w.lower() != answer.lower()]
            distractors = list(dict.fromkeys(distractors))
            if len(distractors) < 3:
                continue
            options = random.sample(distractors, 3) + [answer]
            random.shuffle(options)
            questions.append({"question": prompt, "answer": answer, "options": options})
        elif question_type == "Fill in the blanks":
            questions.append({"question": prompt, "answer": answer, "options": []})
        else:
            questions.append({"question": f"Explain the following: {sentence}", "answer": sentence, "options": []})
    return questions
