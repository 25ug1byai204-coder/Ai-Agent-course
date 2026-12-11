
import chainlit as cl
from agents import Agent, Runner

# Create Nutrition Agent
nutrition_agent = Agent(
    name="Nutrition Agent",
    instructions="You are a nutrition expert. Give simple, healthy food advice."
)

# Handle user messages
@cl.on_message
async def main(message: cl.Message):
    result = await Runner.run(
        nutrition_agent,
        message.content
    )

    await cl.Message(
        content=result.final_output
    ).send()
