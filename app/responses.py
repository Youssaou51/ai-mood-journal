from random import choice

RESPONSES = {
    "happy": [
        "That’s awesome — keep that energy up! 🌞",
        "You’re on fire today, keep going! 🔥",
        "Love that vibe — spread it around 😎"
    ],
    "sad": [
        "Tough day? You’re stronger than you think. 🌧️",
        "It’s okay to slow down — better days are coming. 🌤️",
        "One step at a time — even small progress counts. 💪"
    ],
    "neutral": [
        "A calm day is still progress. 🌱",
        "You’re doing fine — keep your balance. ⚖️"
    ],
    "angry": [
        "Breathe deep — turn that fire into focus 🔥",
        "Pause, exhale, then get back on track. 😌"
    ],
    "stressed": [
        "Overwhelmed? Take 3 slow breaths and start small 🧘",
        "Remember: You don’t need to do everything today 💫"
    ],
    "unknown": [
        "I’m not sure how you feel — wanna tell me more? 🤔",
        "Hmm, that’s interesting — care to elaborate?"
    ]
}

def get_response_for(emotion: str) -> str:
    return choice(RESPONSES.get(emotion, RESPONSES["unknown"]))
