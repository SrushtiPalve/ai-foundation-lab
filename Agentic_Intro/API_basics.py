# install google-genai

import os #operating system = will help with reading the env file
import time # measures how long the request takes and pauses between retries
import random #generates the "jitter" used in the backoff
from dotenv import load_dotenv # reads .env file and loads its contents into environment variables.
from google import genai
from google.genai import types # holds the configuration objects, like temperature settings


# API keys are never hard-coded in the coded, they are always imported from an env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY") # fetches that value. If the variable doesn't exist, it returns None.

# we raise a clear error for missing api key. This stops the script and saves us from an authentication error.
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)

def generate_with_backoff(prompt_text, max_retries=5):
    """
    Calls the Gemini API. If it fails, waits exponentially longer
    (plus random jitter) before retrying.
    """
    for attempt in range(max_retries):
        try:
            start_time = time.time()

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt_text,
                config=types.GenerateContentConfig(
                    temperature=0.7, # balanced creativity 
                    top_p=0.9,
                ),
            )

            duration = time.time() - start_time
            return response.text, duration
        
        except Exception as e:
            print(f"[Warning] Attempt {attempt + 1} failed. Error: {e}")

            if attempt == max_retries - 1:
                print("Max retries reached. Server is unresponsive.")
                raise

            sleep_time = (2 ** attempt) + random.uniform(0, 1)
            print(f"Waiting {sleep_time:.2f} seconds before retrying...")
            time.sleep(sleep_time)

if __name__ == "__main__":
    my_prompt = """
    What is Python?
    """

    print("Sending request to Google servers...\n")
    result_text, time_taken = generate_with_backoff(my_prompt)

    print("--- AI RESPONSE ---")
    print(result_text)
    print("-------------------")
    print(f"\n[Metrics] Request completed in {time_taken:.2f} seconds.")