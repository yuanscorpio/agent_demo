"""
Debug the skills system
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

def debug_skills():
    """Debug the skills system"""
    try:
        from agent_config import AgentConfig

        config = AgentConfig()
        skills_dir = config.get_skills_dir()
        skills_manager = config.get_skills_manager()

        print("Debugging Skills System")
        print("=" * 50)
        print(f"Skills directory: {skills_dir}")

        # Check if skills directory exists
        if not os.path.exists(skills_dir):
            print("Skills directory does not exist!")
            return

        # List all .md files
        print("\nAll .md files in skills directory:")
        for file in os.listdir(skills_dir):
            if file.endswith('.md'):
                print(f"  - {file}")

        # Check index file
        index_file = os.path.join(skills_dir, "skill_index.json")
        print(f"\nIndex file exists: {os.path.exists(index_file)}")

        # Build index manually
        print("\nBuilding skills index manually...")
        index = skills_manager._build_index()
        print(f"Index keys: {list(index.keys())}")

        # List skills from index
        if 'skills' in index:
            print("\nSkills in index:")
            for skill_name, metadata in index['skills'].items():
                print(f"  - {skill_name}:")
                print(f"    Description: {metadata['description']}")
                print(f"    Priority: {metadata['priority']}")
                print(f"    Categories: {metadata['categories']}")
                print(f"    Tags: {metadata['tags']}")

        # Test specific skill content
        print("\nTesting skill content:")
        for skill in ['SKILL.md', 'python_basic.md', 'web_development.md']:
            if os.path.exists(os.path.join(skills_dir, skill)):
                content = skills_manager.get_skill_content(skill, 2)
                print(f"\n{skill} content preview:")
                print(content[:500] + "..." if len(content) > 500 else content)

        return True

    except Exception as e:
        print(f"Debug failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    debug_skills()