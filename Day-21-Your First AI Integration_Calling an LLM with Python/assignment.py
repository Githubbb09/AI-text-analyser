import os
import openai
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


try:
    if not api_key:
        print ("api key is missing")
    client = OpenAI()
    task = input("Enter the prompt : ")
    
    response = client.responses.create(
        model="gpt-6.3-astra",
        instructions="You are a friendly and brilliant teacher. Explain concepts in simple English.",
        input=task
    )

except openai.AuthenticationError:
    print("Check your API key")

except openai.RateLimitError:
    print("API rate limit reached")

except openai.APIConnectionError:
    print("Unable to connect to the API")

else:
    print(response.output_text)