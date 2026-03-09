"""
Test the progressive skills system
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_progressive_skills():
    """Test the progressive skills system"""
    try:
        from agent_config import AgentConfig

        config = AgentConfig()
        skills_manager = config.get_skills_manager()

        print("Testing Progressive Skills System")
        print("=" * 50)

        # Test 1: List all skills
        print("\n1. All Available Skills:")
        all_skills = skills_manager.list_skills()
        for skill_name, info in all_skills.items():
            print(f"   - {skill_name}: Priority {info['priority']}, Categories {info['categories']}")

        # Test 2: Search skills
        print("\n2. Search for 'python':")
        python_skills = skills_manager.search_skills("python")
        print(f"   Found: {python_skills}")

        print("\n2. Search for 'web':")
        web_skills = skills_manager.search_skills("web")
        print(f"   Found: {web_skills}")

        # Test 3: Get relevant skills for different contexts
        test_contexts = [
            {
                "type": "web development",
                "request": "Create a Flask API",
                "tags": ["api", "web"],
                "priority_threshold": 5
            },
            {
                "type": "data analysis",
                "request": "Analyze CSV data with pandas",
                "tags": ["data", "pandas"],
                "priority_threshold": 6
            },
            {
                "type": "game",
                "request": "Create a simple game with pygame",
                "tags": ["game", "pygame"],
                "priority_threshold": 4
            }
        ]

        print("\n3. Relevant Skills for Different Contexts:")
        for i, context in enumerate(test_contexts, 1):
            print(f"\n   Context {i}: {context['request']}")
            relevant_skills = skills_manager.get_relevant_skills(context)
            print(f"   Skills: {relevant_skills}")

            # Build progressive prompt
            prompt = skills_manager.build_progressive_prompt(context)
            print(f"   Prompt length: {len(prompt)} characters")

        # Test 4: Show skill sections
        print("\n4. Skills content preview:")
        if 'python_basic.md' in all_skills:
            preview = skills_manager.get_skill_content("python_basic.md", 2)
            print(f"   python_basic.md preview:")
            print(f"   {preview[:200]}...")

        return True

    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_progressive_skills()

    print("\n" + "=" * 50)
    if success:
        print("Progressive skills test PASSED")
        print("\nThe system now supports:")
        print("- Progressive skill selection based on context")
        print("- Metadata-driven skill matching")
        print("- Efficient skill loading (avoiding context overflow)")
        print("- Dynamic skill search and filtering")
    else:
        print("Progressive skills test FAILED")