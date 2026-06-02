from crewai.flow.flow import Flow, and_, listen, start

class UserRegistrationFlow(Flow):
    @start()
    def collect_user_info(self):
        # Collect basic user information
        print("📋 Collecting user information...")
        self.state["user_info"] = {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+1-555-0123"
        }
        print(f"✅ User info collected: {self.state['user_info']['name']}")

    @listen(collect_user_info)
    def validate_email(self):
        # Parallel process 1: Email validation
        print("📧 Validating email address...")
        import time
        time.sleep(1)  # Simulate processing time
        self.state["email_validated"] = True
        self.state["validation_result"] = "Email is valid and available"
        print(f"✅ Email validation complete: {self.state['validation_result']}")

    @listen(collect_user_info)
    def create_profile(self):
        # Parallel process 2: Profile creation
        print("👤 Creating user profile...")
        import time
        time.sleep(1.5)  # Simulate processing time
        self.state["profile"] = {
            "username": "johndoe123",
            "avatar": "default.jpg",
            "created_at": "2025-09-08"
        }
        print(f"✅ Profile created: {self.state['profile']['username']}")

    @listen(and_(validate_email, create_profile))
    def send_welcome_email(self):
        # This only runs when BOTH email validation AND profile creation are done
        print("\n" + "="*40)
        print("📬 SENDING WELCOME EMAIL")
        print("="*40)
        print(f"To: {self.state['user_info']['email']}")
        print(f"Username: {self.state['profile']['username']}")
        print(f"Email Status: {self.state['validation_result']}")
        print(f"Profile Created: {self.state['profile']['created_at']}")
        self.state["welcome_sent"] = True
        print("✅ Welcome email sent successfully!")

    @listen(and_(validate_email, create_profile, send_welcome_email))
    def log_registration(self):
        # This runs when ALL THREE previous methods are complete
        print("\n" + "="*40)
        print("📝 REGISTRATION COMPLETE")
        print("="*40)
        print("Registration completed successfully!")
        print(f"User: {self.state['user_info']['name']}")
        print(f"Email Validated: {self.state['email_validated']}")
        print(f"Profile Created: {self.state['profile']['username']}")
        print(f"Welcome Email Sent: {self.state['welcome_sent']}")
        
        return f"Registration successful for {self.state['user_info']['name']}"

if __name__ == "__main__":
    print("🚀 Starting User Registration Flow...")
    print("="*50)
    flow = UserRegistrationFlow()
    result = flow.kickoff()
    print("="*50)
    print(f"🏁 Final Result: {result}")
