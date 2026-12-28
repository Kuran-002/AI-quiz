from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def generate_response(notes, instruction, previous_id):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=notes,
        previous_response_id=previous_id,
        instructions=instruction
    )

    return response