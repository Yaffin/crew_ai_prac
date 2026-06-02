from crewai.flow.flow import Flow, listen, start

class UnstructuredExampleFlow(Flow):
    @start()
    def first_method(self):
        # Initialize state with any properties
        self.state["message"] = "Hello from unstructured flow"
        self.state["counter"] = 0
        self.state["user_data"] = {"name": "John", "age": 30}
        print(f"✅ First method - State: {self.state}")

    @listen(first_method)
    def second_method(self):
        # Modify existing state properties
        self.state["counter"] += 1
        self.state["message"] += " - updated"
        # Add new properties dynamically
        self.state["timestamp"] = "2025-09-08"
        print(f"🔄 Second method - State: {self.state}")

    @listen(second_method)
    def third_method(self):
        # Final state modifications
        self.state["counter"] += 1
        self.state["message"] += " - finalized"
        self.state["result"] = f"Completed with {self.state['counter']} steps"
        print(f"🏁 Third method - Final state: {self.state}")
        return self.state["result"]

if __name__ == "__main__":
    flow = UnstructuredExampleFlow()
    final_output = flow.kickoff()
    
    print(f"\n📊 Final Output: {final_output}")
    print(f"🗃️ Final State: {flow.state}")
    print(f"💬 Final Message: {flow.state['message']}")
    print(f"🔢 Counter Value: {flow.state['counter']}")