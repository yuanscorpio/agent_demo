import os
import click
from agent_config import AgentConfig
from main_agent import MainAgent
from sub_agent import SubAgent


def display_banner():
    """Display application banner"""
    banner = """
    ╔══════════════════════════════════════════════════╗
    ║           🤖 Langchain Agent Demo              ║
    ║          Code Generation & Review System         ║
    ╚══════════════════════════════════════════════════╝
    """
    print(banner)


def initialize_application():
    """Initialize the application configuration"""
    try:
        config = AgentConfig()
        config.ensure_directories()
        return config
    except Exception as e:
        print(f"❌ Failed to initialize application: {e}")
        return None


def display_config_status(config: AgentConfig):
    """Display current configuration status"""
    print("\n📋 Configuration Status:")
    print(f"   API Base URL: {config.get_model_config().get('base_url', 'Not set')}")
    print(f"   Model: {config.get_model_config().get('model_name', 'Not set')}")
    print(f"   Skills file exists: {'✅' if config.get_skills_content() else '❌'}")
    print(f"   Output directory: {config.get_output_dir()}")
    print(f"   Skills directory: {config.get_skills_dir()}")


def create_sample_skill_file(config: AgentConfig):
    """Create a sample SKILL.md file if it doesn't exist"""
    skill_file = config.get_skill_file_path()
    if not os.path.exists(skill_file):
        sample_content = """# Code Generation Skills

## Coding Standards
- Use PEP 8 style guidelines
- Write clear, maintainable code
- Include type hints where appropriate
- Use docstrings for all public functions and classes

## Best Practices
- Follow DRY principle (Don't Repeat Yourself)
- Implement proper error handling
- Use meaningful variable and function names
- Keep functions focused and single-purpose

## Technical Requirements
- Include example usage in comments
- Handle edge cases in code
- Add input validation where necessary
- Consider performance implications

## Project-Specific Guidelines
- Import modules explicitly
- Avoid using global variables
- Use context managers for file operations
- Prefer list comprehensions for simple transformations
"""
        try:
            with open(skill_file, 'w', encoding='utf-8') as f:
                f.write(sample_content)
            print(f"\n📝 Created sample skills file at: {skill_file}")
        except Exception as e:
            print(f"⚠️ Could not create sample skills file: {e}")

def manage_skills_menu(config: AgentConfig):
    """Skills management menu"""
    while True:
        print("\n🎛️ Skills Management")
        print("   1. List all available skills")
        print("   2. View active skill")
        print("   3. Switch active skill")
        print("   4. Create new skill")
        print("   5. Edit existing skill")
        print("   6. Delete skill")
        print("   0. Back")

        choice = click.prompt("\nSelect an option", type=int)

        if choice == 1:
            list_all_skills(config)
        elif choice == 2:
            view_active_skill(config)
        elif choice == 3:
            switch_active_skill(config)
        elif choice == 4:
            create_new_skill(config)
        elif choice == 5:
            edit_existing_skill(config)
        elif choice == 6:
            delete_skill(config)
        elif choice == 0:
            break
        else:
            print("⚠️ Invalid option. Please try again.")

        input("\nPress Enter to continue...")

def list_all_skills(config: AgentConfig):
    """List all available skills"""
    available_skills = config.get_available_skills()
    active_skill = config.get_active_skill()

    print("\n📚 Available Skills:")
    print("-" * 50)
    for i, skill in enumerate(available_skills, 1):
        marker = "✅ ACTIVE" if skill == active_skill else "   "
        print(f"{i}. {marker} {skill}")

    if not available_skills:
        print("No skills available. Create some first!")

def view_active_skill(config: AgentConfig):
    """View the currently active skill"""
    active_skill = config.get_active_skill()
    skill_path = config.get_skill_path(active_skill)

    try:
        with open(skill_path, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"\n🎯 Active Skill: {active_skill}")
        print("=" * 50)
        print(content)
    except Exception as e:
        print(f"⚠️ Could not read skill file: {e}")

def switch_active_skill(config: AgentConfig):
    """Switch the active skill"""
    available_skills = config.get_available_skills()

    print("\n🔄 Select skill to activate:")
    for i, skill in enumerate(available_skills, 1):
        marker = " (ACTIVE)" if skill == config.get_active_skill() else ""
        print(f"   {i}. {skill}{marker}")

    choice = click.prompt("Select skill number (0 to cancel)", type=int)

    if 1 <= choice <= len(available_skills):
        selected_skill = available_skills[choice - 1]
        if config.set_active_skill(selected_skill):
            print(f"✅ Switched to skill: {selected_skill}")
        else:
            print("❌ Failed to switch skill")

def create_new_skill(config: AgentConfig):
    """Create a new skill file"""
    skills_dir = config.get_skills_dir()

    print(f"\n📝 Create new skill in: {skills_dir}")
    skill_name = click.prompt("Enter skill filename (e.g., my_project.md)", type=str)

    if not skill_name.endswith('.md'):
        skill_name += '.md'

    if skill_name in config.get_available_skills():
        print(f"⚠️ Skill '{skill_name}' already exists!")
        return

    # Get skill content
    print("\nEnter the skill content (press Ctrl+D or Ctrl+Z to end):")
    print("-" * 50)

    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass

    content = '\n'.join(lines)

    try:
        with open(os.path.join(skills_dir, skill_name), 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Created skill file: {skill_name}")

        # Offer to make it active
        if click.confirm(f"\nWould you like to make '{skill_name}' the active skill?"):
            config.set_active_skill(skill_name)
            print(f"✅ '{skill_name}' is now the active skill")

    except Exception as e:
        print(f"❌ Failed to create skill file: {e}")

def edit_existing_skill(config: AgentConfig):
    """Edit an existing skill file"""
    available_skills = config.get_available_skills()

    print("\n📝 Edit skill:")
    for i, skill in enumerate(available_skills, 1):
        print(f"   {i}. {skill}")

    choice = click.prompt("Select skill to edit (0 to cancel)", type=int)

    if 1 <= choice <= len(available_skills):
        skill_name = available_skills[choice - 1]
        skill_path = config.get_skill_path(skill_name)

        try:
            # Read current content
            with open(skill_path, 'r', encoding='utf-8') as f:
                current_content = f.read()

            print(f"\n📖 Current content of {skill_name}:")
            print("=" * 50)
            print(current_content)

            # Edit content
            print("\nEnter new content (press Ctrl+D or Ctrl+Z to end):")
            print("-" * 50)

            lines = []
            try:
                while True:
                    line = input()
                    lines.append(line)
            except EOFError:
                pass

            new_content = '\n'.join(lines)

            # Save
            with open(skill_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"✅ Updated skill file: {skill_name}")

        except Exception as e:
            print(f"⚠️ Failed to edit skill file: {e}")

def delete_skill(config: AgentConfig):
    """Delete a skill file"""
    available_skills = config.get_available_skills()

    print("\n🗑️ Delete skill:")
    for i, skill in enumerate(available_skills, 1):
        active_marker = " (ACTIVE)" if skill == config.get_active_skill() else ""
        print(f"   {i}. {skill}{active_marker}")

    choice = click.prompt("Select skill to delete (0 to cancel)", type=int)

    if 1 <= choice <= len(available_skills):
        skill_name = available_skills[choice - 1]
        active_skill = config.get_active_skill()

        # Can't delete active skill
        if skill_name == active_skill:
            print("⚠️ Cannot delete the active skill. Please switch to another skill first.")
            return

        # Confirm deletion
        if click.confirm(f"Are you sure you want to delete '{skill_name}'?"):
            try:
                os.remove(config.get_skill_path(skill_name))
                print(f"✅ Deleted skill: {skill_name}")
            except Exception as e:
                print(f"⚠️ Failed to delete skill: {e}")


def main_menu():
    """Display main menu options"""
    print("\n🎯 Main Menu:")
    print("   1. Generate code")
    print("   2. Review code")
    print("   3. View generated files")
    print("   4. View skills file")
    print("   5. Manage skills")
    print("   6. Settings")
    print("   0. Exit")


def generate_code_workflow(config: AgentConfig, main_agent: MainAgent):
    """Code generation workflow"""
    print("\n🔧 Code Generation")

    # Show current active skill
    print(f"🎯 Active Skill: {config.get_active_skill()}")
    print(f"📚 Available Skills: {', '.join(config.get_available_skills()[:3])}{'...' if len(config.get_available_skills()) > 3 else ''}")

    request = click.prompt("Enter your code generation request", type=str)

    if not request.strip():
        print("⚠️ Request cannot be empty")
        return

    # Build context for progressive skills
    context = {
        "type": "code-generation",
        "request": request,
        "priority_threshold": 5,
        "categories": ["general"],
        "tags": ["python", "programming"]
    }

    # Detect domain from request
    if any(keyword in request.lower() for keyword in ['web', 'http', 'api', 'flask']):
        context["categories"].append("web")
        context["tags"].extend(["web", "api"])
    elif any(keyword in request.lower() for keyword in ['data', 'pandas', 'ml', 'machine learning']):
        context["categories"].append("data-science")
        context["tags"].extend(["data-science", "ml"])
    elif any(keyword in request.lower() for keyword in ['game', 'pygame', 'graphics']):
        context["categories"].append("game")
        context["tags"].extend(["game"])

    print("\n✨ Generating code...")
    result = main_agent.generate_code(request, context)

    if result["success"]:
        print(f"\n✅ Code generation successful!")
        print(f"📁 File saved to: {result.get('file_path', 'Unknown')}")
        print(f"📝 Request: {result['request']}")

        # Show which skills were used
        skills_used = result.get('skills_used', [])
        if skills_used:
            print(f"🎨 Skills used: {', '.join(skills_used)}")
        else:
            print("🎨 Skills used: default")

        # Show detected domain
        if context["categories"]:
            print(f"🏷️ Detected domain: {', '.join(context['categories'])}")

        # Offer immediate review
        if click.confirm("\nWould you like to review this code now?"):
            review_single_file(result.get('file_path'), config)
    else:
        print(f"\n❌ Code generation failed: {result.get('error')}")


def review_single_file(file_path: str, config: AgentConfig):
    """Review a single file"""
    if not file_path or not os.path.exists(file_path):
        print(f"⚠️ File not found: {file_path}")
        return

    print(f"\n🔍 Reviewing file: {file_path}")
    sub_agent = SubAgent(config)

    # Read code file
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
    except Exception as e:
        print(f"⚠️ Could not read file: {e}")
        return

    # Review code
    review_result = sub_agent.review_code(code, file_path)

    if review_result["success"]:
        print(f"\n📊 {review_result['file_name']} Review:")
        print("=" * 50)
        print(review_result['detailed_review'])
    else:
        print(f"\n❌ Review failed: {review_result['error']}")


def review_all_generated_files(config: AgentConfig):
    """Review all generated code files"""
    output_dir = config.get_output_dir()
    if not os.path.exists(output_dir):
        print(f"⚠️ Output directory not found: {output_dir}")
        return

    # Get all Python files
    python_files = []
    for file in os.listdir(output_dir):
        if file.endswith('.py'):
            python_files.append(os.path.join(output_dir, file))

    if not python_files:
        print("📂 No generated Python files found")
        return

    print(f"\n📂 Found {len(python_files)} Python files to review")
    sub_agent = SubAgent(config)
    reviews = []

    for file_path in python_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            review_result = sub_agent.review_code(code, file_path)
            reviews.append(review_result)
        except Exception as e:
            print(f"⚠️ Could not review {file_path}: {e}")

    # Generate consolidated report
    if reviews:
        report = sub_agent.generate_report(reviews)
        report_path = os.path.join(output_dir, "code_review_report.md")

        try:
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"\n📋 Generated consolidated report at: {report_path}")
            print("\n📝 Report preview:")
            print("=" * 50)
            print(report[:1000] + "..." if len(report) > 1000 else report)
        except Exception as e:
            print(f"⚠️ Could not save report: {e}")


def view_generated_files(config: AgentConfig):
    """View all generated files"""
    output_dir = config.get_output_dir()
    if not os.path.exists(output_dir):
        print(f"⚠️ Output directory not found: {output_dir}")
        return

    python_files = []
    for file in os.listdir(output_dir):
        if file.endswith('.py'):
            file_path = os.path.join(output_dir, file)
            stat = os.stat(file_path)
            python_files.append((file, stat.st_ctime, stat.st_size))

    if not python_files:
        print("📂 No generated Python files found")
        return

    print(f"\n📂 Generated Python Files ({len(python_files)} files):")
    print("=" * 70)
    for file, ctime, size in sorted(python_files, key=lambda x: x[1], reverse=True):
        print(f"📄 {file} ({size:,} bytes) - {ctime:.0f}")


def view_skills_file(config: AgentConfig):
    """View skills file content"""
    available_skills = config.get_available_skills()
    active_skill = config.get_active_skill()

    print("\n📚 Available Skills:")
    print("-" * 30)
    for i, skill in enumerate(available_skills, 1):
        marker = "✅" if skill == active_skill else "   "
        print(f"{marker} {i}. {skill}")

    print(f"\n🔄 Active Skill: {active_skill}")

    if available_skills:
        choice = click.prompt("\nSelect a skill to view (0 to cancel)", type=int)
        if 1 <= choice <= len(available_skills):
            selected_skill = available_skills[choice - 1]
            skill_path = config.get_skill_path(selected_skill)

            try:
                with open(skill_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                print(f"\n📖 {selected_skill} Content:")
                print("=" * 50)
                print(content)

                # Offer to make it active
                if selected_skill != active_skill:
                    if click.confirm(f"\nWould you like to make '{selected_skill}' the active skill?"):
                        config.set_active_skill(selected_skill)
                        print(f"✅ '{selected_skill}' is now the active skill")

            except Exception as e:
                print(f"⚠️ Could not read skill file: {e}")
        elif choice == 0:
            return


def settings_menu(config: AgentConfig):
    """Settings menu"""
    print("\n⚙️ Settings")
    print("   1. Test API connection")
    print("   2. Regenerate skills file")
    print("   3. Clear output directory")
    print("   0. Back")

    choice = click.prompt("\nSelect an option", type=int)

    if choice == 1:
        test_api_connection(config)
    elif choice == 2:
        create_sample_skill_file(config)
        config.skills_content = config.get_skills_content()
    elif choice == 3:
        clear_output_directory(config)
    elif choice == 0:
        return


def test_api_connection(config: AgentConfig):
    """Test API connection"""
    print("\n🔗 Testing API connection...")
    try:
        provider = config.get_provider()
        model_config = config.get_model_config()

        if provider == "zhipu":
            from langchain_community.chat_models import ChatZhipuAI
            llm = ChatZhipuAI(
                model=model_config.get("model_name", "glm-4"),
                api_key=model_config.get("api_key"),
                temperature=0.0,
                base_url=model_config.get("base_url", "https://open.bigmodel.cn/api/paas/v4")
            )
        else:
            from langchain_openai import ChatOpenAI
            llm = ChatOpenAI(
                base_url=model_config.get("base_url"),
                api_key=model_config.get("api_key"),
                model_name=model_config.get("model_name", "gpt-4"),
                temperature=0.0
            )

        # Test with simple prompt
        response = llm.invoke("Hello, are you working?")
        print(f"✅ API connection successful! (Provider: {provider})")
        print(f"✅ Response: {response.content}")
    except Exception as e:
        print(f"❌ API connection failed: {e}")
        print(f"\n💡 Please check your config.json file:")
        print("   - API key is correctly set")
        print("   - Base URL is correct")
        print("   - Model name is valid")
        print(f"   - Provider: {provider}")


def clear_output_directory(config: AgentConfig):
    """Clear all generated files"""
    output_dir = config.get_output_dir()
    if not os.path.exists(output_dir):
        print(f"⚠️ Directory doesn't exist: {output_dir}")
        return

    python_files = [f for f in os.listdir(output_dir) if f.endswith('.py')]
    if not python_files:
        print("📂 Directory is already empty")
        return

    print(f"\n🗑️ Found {len(python_files)} Python files to delete")
    if click.confirm(f"Delete all files in {output_dir}?"):
        try:
            for file in python_files:
                os.remove(os.path.join(output_dir, file))
            print("✅ All files deleted successfully")
        except Exception as e:
            print(f"❌ Failed to delete files: {e}")


@click.command()
def cli():
    """Langchain Agent Demo - Code Generation & Review System"""
    display_banner()

    # Initialize application
    config = initialize_application()
    if not config:
        return

    # Create sample skills file if needed
    create_sample_skill_file(config)

    # Initialize agents
    main_agent = MainAgent(config)
    sub_agent = SubAgent(config)

    # Main loop
    while True:
        display_config_status(config)
        print()
        main_menu()
        choice = click.prompt("\nSelect an option", type=int)

        if choice == 1:
            generate_code_workflow(config, main_agent)
        elif choice == 2:
            output_dir = config.get_output_dir()
            files = [f for f in os.listdir(output_dir) if f.endswith('.py')]
            if files:
                print("\n📂 Select file to review:")
                for i, file in enumerate(files, 1):
                    print(f"   {i}. {file}")
                file_choice = click.prompt("Select file number", type=int)
                if 1 <= file_choice <= len(files):
                    review_single_file(os.path.join(output_dir, files[file_choice - 1]), config)
                else:
                    print("⚠️ Invalid selection")
            else:
                print("⚠️ No files to review. Generate code first.")
        elif choice == 3:
            view_generated_files(config)
        elif choice == 4:
            view_skills_file(config)
        elif choice == 5:
            manage_skills_menu(config)
        elif choice == 6:
            settings_menu(config)
        elif choice == 0:
            print("\n👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid option. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    cli()