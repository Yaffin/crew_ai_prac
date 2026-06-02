from crewai.flow.flow import Flow, listen, start
from dotenv import load_dotenv
from litellm import completion
import nest_asyncio

# Apply nest_asyncio to allow nested event loops
nest_asyncio.apply()

class HistoricalFigureFlow(Flow):
    model = "gpt-4o-mini"

    @start()
    def generate_historical_figure(self):
        """
        Step 1: Generate a random historical figure from India
        This is the starting point of our flow.
        """
        print("🚀 Starting flow - Generating historical figure...")
        
        response = completion(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": "Generate the name of a random historical figure of india from any time period.",
                },
            ],
        )
        
        historical_figure = response["choices"][0]["message"]["content"]
        print(f"📜 Historical Figure: {historical_figure}")
        return historical_figure

    @listen(generate_historical_figure)
    def create_mini_story(self, historical_figure):
        """
        Step 2: Create a mini story about the historical figure
        This method listens to generate_historical_figure and receives its output.
        """
        print(f"✍️ Creating story about {historical_figure}...")
        
        response = completion(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": f"Create a short, interesting story about {historical_figure} " +
                              "that focuses on a lesser-known aspect of their life (100 words or less).",
                },
            ],
        )
        
        story = response["choices"][0]["message"]["content"]
        print(f"📖 Generated story about {historical_figure}")
        return story

# Execute the flow
if __name__ == "__main__":
    load_dotenv()  # Load environment variables
    flow = HistoricalFigureFlow()
    result = flow.kickoff()
    
    print("\n" + "="*50)
    print("📚 FINAL STORY:")
    print("="*50)
    print(result)
    
    # Optional: Visualize the flow
    try:
        flow.plot()
        print("\n✅ Flow visualization generated!")
    except Exception as e:
        print(f"\n⚠️ Flow visualization not available: {e}")