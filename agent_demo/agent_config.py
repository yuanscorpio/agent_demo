import json
import os
from pathlib import Path
from typing import Dict, Any, List
from simple_skill_manager import SimpleSkillsManager


class AgentConfig:
    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = os.path.join(os.path.dirname(__file__), "config.json")

        self.config_path = config_path
        self.config = self._load_config()
        self.skills_manager = None

    def _load_config(self) -> Dict[str, Any]:
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Config file not found at {self.config_path}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON in config file at {self.config_path}")

    def get_model_config(self) -> Dict[str, Any]:
        return self.config.get("model", {})

    def get_provider(self) -> str:
        """Get model provider (openai, zhipu, etc.)"""
        return self.get_model_config().get("provider", "openai")

    def get_output_dir(self) -> str:
        return self.config.get("paths", {}).get("output_dir", "D:\\ai_study\\agent_demo\\generated_code")

    def get_skills_dir(self) -> str:
        return self.config.get("paths", {}).get("skills_dir", "D:\\ai_study\\agent_demo\\skills")

    def get_skill_file_path(self) -> str:
        skills_dir = self.get_skills_dir()
        return os.path.join(skills_dir, "SKILL.md")

    def get_skills_content(self) -> str:
        """Get the content of the currently active skill file"""
        active_skill = self.get_active_skill()
        skill_file = os.path.join(self.get_skills_dir(), active_skill)

        if os.path.exists(skill_file):
            try:
                with open(skill_file, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Warning: Could not read skills file {skill_file}: {e}")
        return ""

    def get_available_skills(self) -> list:
        """Get list of available skill files"""
        config_skills = self.config.get("skills", {}).get("available", [])
        skills_dir = self.get_skills_dir()

        # Find all .md files in skills directory
        all_skills = []
        for file in os.listdir(skills_dir):
            if file.endswith('.md'):
                all_skills.append(file)

        # Return intersection of configured and available skills
        return list(set(config_skills + all_skills))

    def get_active_skill(self) -> str:
        """Get the currently active skill file name"""
        return self.config.get("skills", {}).get("active", "SKILL.md")

    def set_active_skill(self, skill_name: str):
        """Set the active skill file"""
        if skill_name in self.get_available_skills():
            self.config["skills"]["active"] = skill_name
            return True
        return False

    def get_skill_path(self, skill_name: str = None) -> str:
        """Get the full path to a skill file"""
        if skill_name is None:
            skill_name = self.get_active_skill()

        return os.path.join(self.get_skills_dir(), skill_name)

    def get_skills_manager(self) -> SimpleSkillsManager:
        """Get or create skills manager"""
        if self.skills_manager is None:
            self.skills_manager = SimpleSkillsManager(self.get_skills_dir())
        return self.skills_manager

    def get_progressive_skills_prompt(self, context: Dict[str, Any]) -> str:
        """Get progressive skills prompt based on context"""
        skills_manager = self.get_skills_manager()
        return skills_manager.build_progressive_prompt(context)

    def list_all_skills(self) -> Dict[str, Any]:
        """List all available skills"""
        return self.get_skills_manager().list_skills()

    def search_skills(self, query: str) -> List[str]:
        """Search skills by query"""
        return self.get_skills_manager().search_skills(query)

    def ensure_directories(self):
        """Create necessary directories if they don't exist"""
        Path(self.get_output_dir()).mkdir(parents=True, exist_ok=True)
        Path(self.get_skills_dir()).mkdir(parents=True, exist_ok=True)