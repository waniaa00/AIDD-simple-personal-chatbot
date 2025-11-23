import os
from openai import AsyncOpenAI
from agents import Agent, Runner
from agents import OpenAIChatCompletionsModel
from tools import read_user_profile, update_user_profile
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

def get_agent():
    client = AsyncOpenAI(
        api_key=GEMINI_API_KEY,
        base_url=BASE_URL,
    )
    
    model = OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=client,
    )
    
    agent = Agent(
        model=model,
        name="PersonalAssistant",
        instructions="You are a helpful personal assistant. Greet users by name if known. Detect when users share personal info and save it using tools.",
        tools=[read_user_profile, update_user_profile],
    )
    
    return agent
