from crewai.flow.flow import Flow, listen, or_, start

class OrderProcessingFlow(Flow):
    @start()
    def receive_order(self):
        # Simulating receiving a regular order
        print("📦 Regular order received")
        return "Regular order received: 2 items"

    @start()
    def receive_priority_order(self):
        # Simulating receiving a priority order
        print("⚡ Priority order received")
        return "Priority order received: 1 item"

    @listen(or_(receive_order, receive_priority_order))
    def validate_order(self, result):
        # This method triggers when EITHER regular OR priority order is received
        print(f"✅ Validating order: {result}")
        return f"Validating order: {result}"

    @listen(validate_order)
    def process_payment(self, result):
        print(f"💳 Processing payment for: {result}")
        return f"Processing payment for: {result}"

    @listen(or_(validate_order, process_payment))
    def log_activity(self, result):
        # This logs activity from EITHER validation OR payment processing
        print(f"📝 Activity Log: {result}")
        return f"Logged: {result}"

if __name__ == "__main__":
    print("🚀 Starting Order Processing Flow...")
    print("="*50)
    flow = OrderProcessingFlow()
    result = flow.kickoff()
    print("="*50)
    print(f"🏁 Flow completed: {result}")