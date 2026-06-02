from crewai.flow.flow import Flow, listen, start
from dotenv import load_dotenv
from litellm import completion
import nest_asyncio

nest_asyncio.apply()

class TechnologyExplanationFlow(Flow):
    model = "gpt-4o-mini"
    
    @start()
    def generate_tech_topic(self):
        """
        TODO: Generate a random technology topic
        Hint: Ask for a random technology concept like AI, blockchain, etc.
        """
        print("🔬 Generating random technology topic...")
        
        # Your code here - make API call to generate tech topic
        # Return the technology name
        
    @listen(generate_tech_topic)
    def create_explanation(self, tech_topic):
        """
        TODO: Create a beginner-friendly explanation of the technology
        Hint: Ask for a simple explanation that anyone can understand
        """
        print(f"📝 Creating explanation for {tech_topic}...")
        
        # Your code here - create explanation using the tech_topic
        # Return the explanation

if __name__ == "__main__":
    load_dotenv()
    flow = TechnologyExplanationFlow()
    result = flow.kickoff()
    
    print("\n" + "="*50)
    print("🚀 TECHNOLOGY EXPLANATION:")
    print("="*50)
    print(result)