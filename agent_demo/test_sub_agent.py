"""
Test script for sub_agent functionality
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_sub_agent():
    """Test sub_agent creation and basic functionality"""
    try:
        from agent_config import AgentConfig
        from sub_agent import SubAgent

        config = AgentConfig()
        sub_agent = SubAgent(config)

        print("Sub-Agent created successfully")
        print(f"Provider: {config.get_provider()}")

        # Test with simple code
        simple_code = """def hello():
    print("Hello, World!")

hello()"""

        review_result = sub_agent.review_code(simple_code, "test.py")

        if review_result["success"]:
            print("Code review completed successfully")
            print(f"Review length: {len(review_result['detailed_review'])} characters")
        else:
            print(f"Code review failed: {review_result.get('error', 'Unknown error')}")

        return True
    except Exception as e:
        print(f"Sub-Agent test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Testing Sub-Agent")
    print("=" * 30)

    success = test_sub_agent()

    print("\n" + "=" * 30)
    if success:
        print("Sub-Agent test PASSED")
    else:
        print("Sub-Agent test FAILED")