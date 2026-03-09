"""
Simple Skills Manager - Basic version of progressive disclosure
"""
import json
import os
from pathlib import Path
from typing import Dict, List, Any
import re

class SimpleSkillsManager:
    """Simple skills manager with basic progressive disclosure"""

    def __init__(self, skills_dir: str):
        self.skills_dir = Path(skills_dir)
        self.skills_dir.mkdir(parents=True, exist_ok=True)
        self.skills_index = self._load_skills_index()

    def _load_skills_index(self):
        """Load skills index"""
        index_file = self.skills_dir / "skill_index.json"

        if index_file.exists():
            try:
                with open(index_file, 'r', encoding='utf-8') as f:
                    index = json.load(f)
            except:
                index = self._build_index()
        else:
            index = self._build_index()

        return index

    def _build_index(self):
        """Build skills index"""
        index = {"skills": {}}

        for skill_file in self.skills_dir.glob("*.md"):
            if skill_file.name == "skill_index.json":
                continue

            try:
                content = skill_file.read_text(encoding='utf-8')

                # Extract metadata from content
                metadata = self._extract_metadata(skill_file.name, content)
                index["skills"][skill_file.name] = metadata

            except Exception as e:
                print(f"Warning: Could not process {skill_file}: {e}")

        # Save index
        index_file = self.skills_dir / "skill_index.json"
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(index, f, indent=2, ensure_ascii=False)

        return index

    def _extract_metadata(self, filename: str, content: str) -> Dict[str, Any]:
        """Extract metadata from skill file content"""
        # Try to find sections in the content
        sections = []
        for line in content.split('\n'):
            if line.startswith('## '):
                sections.append(line[3:].strip())

        # Extract description from first line after frontmatter or title
        description = ""
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line and not line.startswith('---') and not line.startswith('#'):
                description = line[:100] + "..." if len(line) > 100 else line
                break

        # Determine categories based on filename
        categories = []
        file_lower = filename.lower()
        if any(keyword in file_lower for keyword in ['python', 'general']):
            categories = ['general']
        elif any(keyword in file_lower for keyword in ['web', 'http', 'api']):
            categories = ['web']
        elif any(keyword in file_lower for keyword in ['data', 'ml', 'ai']):
            categories = ['data-science']
        elif any(keyword in file_lower for keyword in ['game']):
            categories = ['game']

        # Extract tags from content
        tags = []
        tags_in_content = ['python', 'web', 'data', 'game', 'api', 'ml', 'general']
        for tag in tags_in_content:
            if tag in content.lower():
                tags.append(tag)

        # Priority based on filename
        priority = 5
        if filename == 'SKILL.md':
            priority = 9
        elif filename in ['web_development.md', 'python_basic.md']:
            priority = 7
        elif filename == 'data_science.md':
            priority = 6
        elif filename == 'game_development.md':
            priority = 5

        return {
            'description': description,
            'sections': sections,
            'categories': categories,
            'tags': tags,
            'priority': priority,
            'size': len(content)
        }

    def get_relevant_skills(self, context: Dict[str, Any]) -> List[str]:
        """Get skills relevant to the current context"""
        skills = self.skills_index['skills']
        relevant_skills = []
        priority_threshold = context.get('priority_threshold', 5)

        for skill_name, metadata in skills.items():
            if metadata['priority'] < priority_threshold:
                continue

            # Check category match
            if 'categories' in context:
                if any(cat in metadata['categories'] for cat in context['categories']):
                    relevant_skills.append(skill_name)
                    continue

            # Check tag match
            if 'tags' in context:
                if any(tag in metadata['tags'] for tag in context['tags']):
                    relevant_skills.append(skill_name)
                    continue

        # Sort by priority
        relevant_skills.sort(key=lambda x: skills[x]['priority'], reverse=True)

        # Limit to avoid context overflow
        return relevant_skills[:3]

    def get_skill_content(self, skill_name: str, max_sections: int = 3) -> str:
        """Get content from a specific skill with section limiting"""
        skill_file = self.skills_dir / skill_name
        if not skill_file.exists():
            return f"Skill file not found: {skill_name}"

        try:
            content = skill_file.read_text(encoding='utf-8')
            metadata = self.skills_index['skills'].get(skill_name, {})
            sections = metadata.get('sections', [])

            # If we have metadata, extract only key sections
            if sections and len(sections) > max_sections:
                # Build content with only key sections
                key_sections = sections[:max_sections]
                new_content = f"# {skill_name}\n\n"

                for section in sections:
                    if section in key_sections:
                        section_pattern = rf'## {section}\s*\n(.*?)(?=##|\Z)'
                        match = re.search(section_pattern, content, re.DOTALL)
                        if match:
                            new_content += f"## {section}\n{match.group(1).strip()}\n\n"

                return new_content.strip()

            return content

        except Exception as e:
            return f"Error reading skill file: {e}"

    def build_progressive_prompt(self, context: Dict[str, Any]) -> str:
        """Build prompt with progressive skill disclosure"""
        relevant_skills = self.get_relevant_skills(context)

        if not relevant_skills:
            return "## General Guidelines\n- Write clean, maintainable code\n- Follow best practices\n\n"

        prompt_parts = ["## Relevant Skills Guidelines\n"]

        for i, skill_name in enumerate(relevant_skills):
            metadata = self.skills_index['skills'][skill_name]

            prompt_parts.append(f"### Skill: {skill_name}")
            prompt_parts.append(f"Priority: {metadata['priority']}")
            prompt_parts.append(f"Categories: {', '.join(metadata['categories'])}")
            prompt_parts.append("")

            # Add key sections
            skill_content = self.get_skill_content(skill_name)
            if skill_content:
                prompt_parts.append(skill_content)
                prompt_parts.append("")

        return "\n".join(prompt_parts)

    def list_skills(self) -> Dict[str, Any]:
        """List all available skills"""
        return self.skills_index['skills']

    def search_skills(self, query: str) -> List[str]:
        """Search skills by query"""
        query = query.lower()
        matching_skills = []

        for skill_name, metadata in self.skills_index['skills'].items():
            if (query in skill_name.lower() or
                query in metadata['description'].lower() or
                any(query in tag.lower() for tag in metadata['tags'])):
                matching_skills.append(skill_name)

        return matching_skills