from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled
from openai import AsyncOpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr
import os

load_dotenv(override=True)

MODEL_NAME = "claude-haiku-5-5"

anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_BASE_URL = "https://api.anthropic.com/v1/"
anthropic_client = AsyncOpenAI(
    api_key=anthropic_api_key,
    base_url=ANTHROPIC_BASE_URL,
)
model = OpenAIChatCompletionsModel(
    model=MODEL_NAME,
    openai_client=anthropic_client,
)
set_tracing_disabled(True)

agent = Agent(
    name="Digital Twin",
    instructions=TWIN_SYSTEM_PROMPT,
    model=model,
    tools=tools,
)


def chat(message, history):
    messages = history + [{"role": "user", "content": message}]
    result = Runner.run_sync(agent, messages)
    return result.final_output


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        cache_examples=False,
        title="Digital Twin",
        description="Talk to my AI twin about my career",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
