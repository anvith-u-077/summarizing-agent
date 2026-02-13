import os
import time
import google.generativeai as genai
import agentops
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialize AgentOps
agentops.init(os.getenv("AGENTOPS_API_KEY"))


def summarize_text(text):
    """
    Summarize the given text using Gemini API
    """
    if not text.strip():
        return "Input text cannot be empty.", 0

    start_time = time.time()

    try:
        # Create Gemini model
        model = genai.GenerativeModel('gemini-flash-latest')
        
        # Generate summary
        prompt = f"Summarize the following text clearly and concisely:\n\n{text}"
        response = model.generate_content(prompt)
        
        summary = response.text
        latency = time.time() - start_time

        return summary, latency

    except Exception as e:
        return f"Error occurred: {str(e)}", 0


if __name__ == "__main__":

    print("\n===== AI Summarizer Agent =====\n")

    session_id = input("Enter Session ID: ")
    text = input("\nEnter text to summarize:\n")

    summary, latency = summarize_text(text)

    print("\n===== Summary =====")
    print(summary)

    print(f"\nLatency: {latency:.2f} seconds")

# Made with Bob
