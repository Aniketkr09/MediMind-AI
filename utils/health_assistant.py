"""Offline-first, safety-aware health-information helper. This is not a diagnostic model."""


_URGENT_TERMS = (
    "severe chest pain", "chest pain and difficulty breathing", "can't breathe",
    "cannot breathe", "difficulty breathing", "trouble breathing", "unconscious",
    "loss of consciousness", "face drooping", "sudden weakness",
    "one-sided weakness", "uncontrolled bleeding", "overdose", "poisoning",
)


def get_response(question):
    text = " ".join(str(question).strip().lower().split())
    if not text:
        return "Share a general health or wellness question and I’ll look for a relevant topic in the local MediMind information library."

    if any(term in text for term in _URGENT_TERMS):
        return (
            "**This could be an emergency.** Please contact your local emergency services or go to an emergency department now. "
            "Do not wait for an online response. If someone else is nearby, ask them to stay with you while help is arranged."
        )

    if "stroke" in text or "seizure" in text:
        return "A suspected stroke or seizure needs urgent in-person assessment. If you or someone nearby may be experiencing one now, contact local emergency services immediately. I can't diagnose or rule one out in chat."

    if any(word in text for word in ("dose", "dosage", "how much", "how many tablets", "take how many")) or any(
        medicine in text for medicine in ("paracetamol", "acetaminophen", "ibuprofen", "amoxicillin", "metformin", "aspirin", "omeprazole")
    ):
        return "The bundled medicine catalogue is an unverified starter dataset, so I won’t use it to answer medicine-specific questions. I can’t confirm a personal dose or recommend starting, stopping or combining medicines. Check the official leaflet for your exact product and ask a pharmacist or prescriber about your circumstances."

    if any(word in text for word in ("diet", "nutrition", "eat", "food", "meal")):
        return "For general wellness, aim for a varied mix of vegetables and fruit, protein-rich foods, and fibre-rich staples where available. Needs differ by person and condition; a clinician or registered dietitian can help with a plan that is right for you."
    if any(word in text for word in ("exercise", "workout", "fitness", "activity", "steps")):
        return "Choose movement that fits your current ability, and increase gradually. If activity causes chest discomfort, unusual breathlessness or faintness, stop and seek medical guidance. A clinician can advise if you have a health condition or are returning after an injury."
    if any(word in text for word in ("sleep", "insomnia", "tired")):
        return "A regular bedtime and wake time, a calming wind-down and a comfortable sleep environment may help. Ongoing sleep difficulties, severe daytime sleepiness or breathing pauses during sleep are good reasons to speak with a health professional."
    if any(word in text for word in ("fever", "cough", "headache", "rash", "nausea", "symptom", "pain")):
        return "I can’t identify the cause of symptoms or assess how serious they are in chat. Note when they began, what makes them better or worse, and any medicines you take; share these details with a clinician. Seek urgent care for sudden, severe or rapidly worsening symptoms."
    if any(word in text for word in ("hello", "hi", "help", "what can you", "topics")):
        return "I can share general educational information about common symptoms, everyday nutrition, movement, sleep and medicine-library entries. I can’t diagnose, read personal risk, or suggest a personal dose. For serious or worsening symptoms, contact a clinician."
    return "I couldn’t find a useful match in the local health-information library. I don’t have access to a live clinician or a diagnostic engine. You can ask about a common symptom, general nutrition, movement, sleep or an entry in the medicine library."
