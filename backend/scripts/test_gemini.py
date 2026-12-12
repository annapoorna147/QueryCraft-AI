from app.services.ai.gemini_service import (
    GEMINI_MODEL,
    generate_text,
)


if __name__ == "__main__":
    print("Testing Gemini API...")
    print(f"Model: {GEMINI_MODEL}")

    response = generate_text(
        "Reply with exactly this sentence: "
        "QueryCraft AI Gemini connection successful."
    )

    print("\nGemini response:")
    print(response)

    print("\nGEMINI CONNECTION TEST PASSED")
