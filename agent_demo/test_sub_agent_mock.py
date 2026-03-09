"""
Mock test for sub_agent without API calls
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_sub_agent_mock():
    """Test sub_agent with mocked LLM"""
    try:
        from agent_config import AgentConfig
        from sub_agent import SubAgent

        config = AgentConfig()

        # Test basic functionality without LLM
        print("Configuration loaded successfully")
        print(f"Provider: {config.get_provider()}")

        # Test basic analysis with simple code
        simple_code = """def hello():
    print("Hello, World!")

hello()"""

        # Test _basic_analysis method directly
        sub_agent = SubAgent(config)
        analysis = sub_agent._basic_analysis(simple_code)

        print("Basic analysis completed:")
        print(f"- Line count: {analysis.get('line_count', 0)}")
        print(f"- Function count: {analysis.get('function_count', 0)}")
        print(f"- Class count: {analysis.get('class_count', 0)}")
        print(f"- Issues: {analysis.get('issues', [])}")

        # Test prompt creation
        review_prompt = sub_agent._create_review_prompt(simple_code, "test.py", analysis)
        print(f"\nReview prompt length: {len(review_prompt)} characters")
        print("Review preview:")
        print(review_prompt[:200] + "..." if len(review_prompt) > 200 else review_prompt)

        return True
    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Testing Sub-Agent (Mock)")
    print("=" * 40)

    success = test_sub_agent_mock()

    print("\n" + "=" * 40)
    if success:
        print("Sub-Agent mock test PASSED")
        print("The fix for review_prompt.format() should work correctly")
    else:
        print("Sub-Agent mock test FAILED")