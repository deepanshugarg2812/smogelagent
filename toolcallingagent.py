from smolagents import ToolCallingAgent, WebSearchTool, InferenceClientModel

model = InferenceClientModel(
    model_id="Qwen/Qwen2.5-72B-Instruct"
)

agent = ToolCallingAgent(
    tools=[WebSearchTool()],
    model=model
)

agent.run("Search for the best music recommendations for a party at Wayne's mansion.")