"""
Test basic analysis functionality without LLM
"""
import ast
import os
import sys
sys.path.append(os.path.dirname(__file__))

def test_basic_analysis():
    """Test the _basic_analysis method directly"""
    try:
        from agent_config import AgentConfig
        from sub_agent import SubAgent

        config = AgentConfig()

        # Create a SubAgent instance but skip LLM initialization
        sub_agent = object.__new__(SubAgent)  # Create instance without __init__
        sub_agent.config = config

        # Test code samples
        test_codes = [
            ("Simple function", """def hello():
    print("Hello, World!")"""),

            ("Class with methods", """class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b"""),

            ("Code with issues", """def bad_function(x):
    # Missing docstring
    result = x * 2
    return result"""),
        ]

        print("Testing basic analysis functionality")
        print("=" * 50)

        for name, code in test_codes:
            print(f"\nTest: {name}")
            print("-" * 30)

            analysis = sub_agent._basic_analysis(code)

            if "syntax_error" in analysis:
                print(f"Syntax Error: {analysis['syntax_error']}")
            elif "analysis_error" in analysis:
                print(f"Analysis Error: {analysis['analysis_error']}")
            else:
                print(f"Line count: {analysis.get('line_count', 0)}")
                print(f"Function count: {analysis.get('function_count', 0)}")
                print(f"Class count: {analysis.get('class_count', 0)}")
                print(f"Has imports: {analysis.get('has_imports', False)}")
                if analysis.get('issues'):
                    print(f"Issues: {', '.join(analysis['issues'])}")

        # Test prompt creation
        print("\n\nTesting prompt creation")
        print("=" * 50)

        code = """def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)"""

        analysis = sub_agent._basic_analysis(code)
        review_prompt = sub_agent._create_review_prompt("fibonacci.py", code, analysis)

        print(f"Review prompt created successfully")
        print(f"Prompt length: {len(review_prompt)} characters")
        print("\nPrompt preview (first 300 chars):")
        print(review_prompt[:300] + "..." if len(review_prompt) > 300 else review_prompt)

        return True
    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_basic_analysis()

    print("\n" + "=" * 50)
    if success:
        print("Basic analysis test PASSED")
        print("The fix for review_prompt.format() should work correctly")
        print("\nTo test the full functionality:")
        print("1. Install missing packages: pip install langchain-community")
        print("2. Set up your Zhipu AI API key")
        print("3. Run: python test_sub_agent.py")
    else:
        print("Basic analysis test FAILED")