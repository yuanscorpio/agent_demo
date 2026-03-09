"""
Basic test script to verify the agent demo installation
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_imports():
    """Test that all modules can be imported"""
    try:
        from agent_config import AgentConfig
        from main_agent import MainAgent
        from sub_agent import SubAgent
        print("✅ All imports successful")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test configuration loading"""
    try:
        from agent_config import AgentConfig
        config = AgentConfig()
        print(f"✅ Configuration loaded")
        print(f"   Provider: {config.get_provider()}")
        print(f"   API URL: {config.get_model_config().get('base_url')}")
        print(f"   Skills available: {'Yes' if config.get_skills_content() else 'No'}")
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_directories():
    """Test that required directories exist"""
    from agent_config import AgentConfig
    config = AgentConfig()

    output_dir = config.get_output_dir()
    skills_dir = config.get_skills_dir()

    success = True

    if not os.path.exists(output_dir):
        print(f"❌ Output directory missing: {output_dir}")
        success = False
    else:
        print(f"✅ Output directory exists: {output_dir}")

    if not os.path.exists(skills_dir):
        print(f"❌ Skills directory missing: {skills_dir}")
        success = False
    else:
        print(f"✅ Skills directory exists: {skills_dir}")

    return success

if __name__ == "__main__":
    print("Testing Agent Demo Installation\n")

    results = []
    results.append(("Imports", test_imports()))
    results.append(("Configuration", test_config()))
    results.append(("Directories", test_directories()))

    print("\n" + "="*40)
    print("Test Summary:")
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")

    if all(result[1] for result in results):
        print("\nAll tests passed! The installation is ready.")
        print("\nNext steps:")
        print("1. Update config.json with your API credentials")
        print("2. Run 'python main.py' to start the application")
    else:
        print("\nSome tests failed. Please check the errors above.")