"""
Simple test without emojis to verify the agent demo works
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_config():
    """Test configuration loading"""
    try:
        from agent_config import AgentConfig
        config = AgentConfig()
        print(f"Configuration loaded successfully")
        print(f"Provider: {config.get_provider()}")
        print(f"API Base URL: {config.get_model_config().get('base_url')}")
        print(f"Skills available: {'Yes' if config.get_skills_content() else 'No'}")
        return True
    except Exception as e:
        print(f"Configuration error: {e}")
        return False

def test_agent_creation():
    """Test agent creation"""
    try:
        from agent_config import AgentConfig
        from main_agent import MainAgent
        from sub_agent import SubAgent

        config = AgentConfig()
        main_agent = MainAgent(config)
        sub_agent = SubAgent(config)

        print("Agents created successfully")
        return True
    except Exception as e:
        print(f"Agent creation error: {e}")
        return False

if __name__ == "__main__":
    print("Testing Agent Demo Installation")
    print("=" * 40)

    results = []
    results.append(("Configuration", test_config()))
    results.append(("Agent Creation", test_agent_creation()))

    print("\n" + "=" * 40)
    print("Test Summary:")
    for test_name, passed in results:
        status = "PASS" if passed else "FAIL"
        print(f"{test_name}: {status}")

    if all(result[1] for result in results):
        print("\nAll tests passed! The installation is ready.")
        print("\nNext steps:")
        print("1. Update config.json with your API credentials")
        print("2. Run 'python main.py' to start the application")
    else:
        print("\nSome tests failed. Please check the errors above.")