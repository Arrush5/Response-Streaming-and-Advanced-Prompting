import os
from google import genai
from dotenv import load_dotenv

# ---------- Load Environment Variables ----------
load_dotenv()  # Loads variables from .env file

# Fetch API Key
g_key = os.getenv("g")

# Initialize the Gemini client 
client = genai.Client(api_key=g_key)
MODEL_ID = "gemini-2.5-flash"

def run_few_shot_example():
    """
    Demonstrates Few-Shot Prompting by providing examples 
    in the prompt before asking the actual question.
    """
    print("========================================")
    print("1. FEW-SHOT PROMPTING EXPERIMENT")
    print("========================================\n")
    
    prompt = """
    Classify the sentiment of the following text. 

    Text: The battery life on this phone is incredible!
    Sentiment: Positive

    Text: I waited two hours for my delivery, completely unacceptable.
    Sentiment: Negative

    Text: The package arrived on Tuesday.
    Sentiment: Neutral

    Text: I was really hoping this software would solve my issues, but it just crashes every time I open a file.
    Sentiment:
    """
    
    print("Sending prompt to Gemini...\n")
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    print(f"Output: {response.text}\n")


def run_chain_of_thought_example():
    """
    Demonstrates Chain-of-Thought (CoT) Prompting by explicitly 
    asking the model to think step-by-step.
    """
    print("========================================")
    print("2. CHAIN-OF-THOUGHT (CoT) PROMPTING")
    print("========================================\n")
    
    prompt = """
    Solve this logic puzzle. Let's think step by step to ensure we get the right answer:
    
    A cafeteria has 23 apples. If they used 20 to make lunch and bought 6 more, how many apples do they have?
    """
    
    print("Sending prompt to Gemini...\n")
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    print(f"Output:\n{response.text}\n")


if __name__ == "__main__":
    try:
        run_few_shot_example()
        run_chain_of_thought_example()
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please ensure your GEMINI_API_KEY environment variable is set.")