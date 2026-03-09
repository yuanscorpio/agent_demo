"""
Test context-based skill matching
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_context_matching():
    """Test context-based skill matching"""
    try:
        from agent_config import AgentConfig

        config = AgentConfig()
        skills_manager = config.get_skills_manager()

        print("Testing Context-Based Skill Matching")
        print("=" * 50)

        # Test contexts
        test_contexts = [
            {
                "type": "web development",
                "request": "Create a Flask API",
                "tags": ["api", "web"],
                "priority_threshold": 5,
                "categories": ["web"]
            },
            {
                "type": "data analysis",
                "request": "Analyze CSV data with pandas",
                "tags": ["data", "pandas"],
                "priority_threshold": 6,
                "categories": ["data-science"]
            },
            {
                "type": "general",
                "request": "Write a simple utility function",
                "priority_threshold": 5,
                "categories": ["general"]
            }
        ]

        for i, context in enumerate(test_contexts, 1):
            print(f"\n--- Context {i}: {context['request']} ---")

            relevant_skills = skills_manager.get_relevant_skills(context)
            print(f"Relevant skills: {relevant_skills}")

            # Build progressive prompt
            prompt = skills_manager.build_progressive_prompt(context)
            print(f"Prompt length: {len(prompt)} characters")

            print("\nPrompt preview:")
            print("-" * 30)
            print(prompt[:500] + "..." if len(prompt) > 500 else prompt)

        return True

    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_context_matching()

    print("\n" + "=" * 50)
    if success:
        print("Context matching test PASSED!")
        print("\nBenefits of progressive skills:")
        print("1. Only relevant skills are loaded")
        print("2. Context-aware skill selection")
        print("3. Efficient use of token budget")
        print("4. Better targeted code generation")
    else:
        print("Context matching test FAILED")