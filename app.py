import chainlit as cl
from agents import Runner
from agent import get_agent

@cl.on_chat_start
async def start():
    agent = get_agent()
    cl.user_session.set("agent", agent)
    await cl.Message(content="Hello, how can I assist you today?").send()

@cl.on_message
async def main(message: cl.Message):
    agent = cl.user_session.get("agent")
    
    try:
        # Use Runner.run for async execution
        result = await Runner.run(agent, message.content)
        
        # Extract final output
        response_text = str(result.final_output)
        
        await cl.Message(content=response_text).send()
        
    except Exception as e:
        await cl.Message(content=f"Error: {str(e)}").send()
