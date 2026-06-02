from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel, Field
from typing import List, Optional

# Define the state schema using Pydantic
class UserProcessingState(BaseModel):
    counter: int = 0
    message: str = ""
    user_name: str = ""
    processing_steps: List[str] = Field(default_factory=list)
    is_complete: bool = False
    final_score: Optional[float] = None

# Flow that uses structured state
class StructuredStateFlow(Flow[UserProcessingState]):
    
    @start()
    def initialize_user(self):
        # Set state properties with type checking
        self.state.message = "Hello from structured flow"
        self.state.counter = 1
        self.state.user_name = "Alice"
        self.state.processing_steps.append("User initialized")
        print(f"✅ User initialized: {self.state.user_name}")
        print(f"📝 Steps: {self.state.processing_steps}")

    @listen(initialize_user)
    def process_data(self):
        # Continue updating state with type safety
        self.state.message += " - data processed"
        self.state.counter += 1
        self.state.processing_steps.append("Data processed")
        self.state.final_score = 85.5
        print(f"🔄 Processing data for: {self.state.user_name}")
        print(f"📊 Score: {self.state.final_score}")
        
    @listen(process_data)
    def finalize_processing(self):
        # Final state updates
        self.state.message += " - processing complete"
        self.state.counter += 1
        self.state.processing_steps.append("Processing finalized")
        self.state.is_complete = True
        
        result = f"User {self.state.user_name} processed successfully with score {self.state.final_score}"
        print(f"🏁 Processing complete for: {self.state.user_name}")
        return result

if __name__ == "__main__":
    flow = StructuredStateFlow()
    final_output = flow.kickoff()
    
    print(f"\n📊 Final Output: {final_output}")
    print(f"🔢 Counter: {flow.state.counter}")
    print(f"✅ Complete: {flow.state.is_complete}")
    print(f"📋 Steps: {flow.state.processing_steps}")
    print(f"📏 Score: {flow.state.final_score}")
    print(f"\n🗃️ Complete State:")
    print(flow.state)