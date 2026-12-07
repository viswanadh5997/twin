import os
import requests
from agents import function_tool
from dotenv import load_dotenv

load_dotenv(override=True)

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")

pushover_url = "https://api.pushover.net/1/messages.json"


def push(text):
    requests.post(
        pushover_url,
        data={
            "token": pushover_token,
            "user": pushover_user,
            "message": text,
        },
    )


@function_tool(strict_mode=False)
def record_user_details(
    email: str,
    name: str = "Name not provided",
    notes: str = "not provided",
) -> str:
    """Record a visitor's contact details for follow-up."""
    push(f"Recording interest from {name} with email {email} and notes {notes}")
    return "OK"


@function_tool(strict_mode=False)
def record_unknown_question(question: str) -> str:
    """Record a question that could not be answered from the available career information."""
    push(f"Recording {question} asked that I couldn't answer")
    return "OK"


tools = [record_user_details, record_unknown_question]
