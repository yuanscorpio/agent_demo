"""
Skills Manager - Advanced skill system with progressive disclosure
"""
import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
import re
from dataclasses import dataclass

@dataclass
class SkillMetadata:
    """Metadata for a skill file"""
    name: str
    description: str
    tags: List[str]
    priority: int
    categories: List[str]
    file_path: str
    size: int

class SkillsManager:
    """Advanced skills manager with progressive disclosure"""

    def __init__(self, skills_dir: str):
        self.skills_dir = Path(skills_dir)
        self.skills_dir.mkdir(parents=True, exist_ok=True)
        self.metadata_cache: Dict[str, SkillMetadata] = {}
        self.skill_index: Dict[str, Dict] = {}
        self._load_skill_index()

    def _load_skill_index(self):
        """Load or create skill index"""
        index_file = self.skills_dir / "skill_index.json"

        if index_file.exists():
            try:
                with open(index_file, 'r', encoding='utf-8') as f:
                    self.skill_index = json.load(f)
            except:
                self.skill_index = {}
        else:
            self.skill_index = {}
            self._rebuild_index()

    def _rebuild_index(self):
        """Rebuild skill index from all skill files"""
        index = {
            "skills": {},
            "categories": {},
            "tags": {}
        }

        for skill_file in self.skills_dir.glob("*.md"):
            if skill_file.name == "skill_index.json":
                continue

            try:
                metadata = self._extract_metadata(skill_file)
                index["skills"][skill_file.name] = {
                    "description": metadata.description,
                    "tags": metadata.tags,
                    "priority": metadata.priority,
                    "categories": metadata.categories,
                    "size": metadata.size
                }

                # Update category index
                for category in metadata.categories:
                    if category not in index["categories"]:
                        index["categories"][category] = []
                    index["categories"][category].append(skill_file.name)

                # Update tag index
                for tag in metadata.tags:
                    if tag not in index["tags"]:
                        index["tags"][tag] = []
                    index["tags"][tag].append(skill_file.name)

            except Exception as e:
                print(f"Warning: Could not process {skill_file}: {e}")

        self.skill_index = index
        self._save_index()

    def _extract_metadata(self, skill_file: Path) -> SkillMetadata:
        """Extract metadata from skill file"""
        try:
            content = skill_file.read_text(encoding='utf-8')
        except Exception as e:
            print(f"Error reading file {skill_file}: {e}")
            # Return default metadata
            return SkillMetadata(
                name=skill_file.name,
                description="",
                tags=[],
                priority=5,
                categories=[],
                file_path=str(skill_file),
                size=0
            )

        # Extract YAML frontmatter if present
        frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*?)$', content, re.DOTALL)
        frontmatter = {}
        main_content = content

        if frontmatter_match:
            frontmatter_text = frontmatter_match.group(1)
            main_content = frontmatter_match.group(2)

            # Parse simple YAML
            for line in frontmatter_text.split('\n'):
                line = line.strip()
                if line and ':' in line:
                    key, value = line.split(':', 1)
                    key = key.strip()
                    value = value.strip()

                    # Parse lists
                    if value.startswith('[') and value.endswith(']'):
                        # Handle escaped quotes and spaces
                        value = value.strip('[]')
                        items = []
                        for item in value.split(','):
                            item = item.strip().strip('\'"')
                            if item:
                                items.append(item)
                        value = items
                    # Parse booleans
                    elif value.lower() in ('true', 'false'):
                        value = value.lower() == 'true'
                    # Parse numbers
                    elif value.isdigit():
                        value = int(value)

                    frontmatter[key] = value

        # Extract description from first paragraph if not in frontmatter
        if 'description' not in frontmatter:
            lines = main_content.strip().split('\n')
            if lines and lines[0].strip():
                # Remove leading # for titles
                first_line = lines[0].strip()
                if first_line.startswith('#'):
                    frontmatter['description'] = first_line[1:].strip()
                else:
                    frontmatter['description'] = first_line

        # Extract categories from file name or content
        categories = frontmatter.get('categories', [])
        if not categories:
            # Default categories based on file name patterns
            file_name = skill_file.stem.lower()
            if any(keyword in file_name for keyword in ['python', 'general']):
                categories = ['general']
            elif any(keyword in file_name for keyword in ['web', 'http', 'api']):
                categories = ['web']
            elif any(keyword in file_name for keyword in ['data', 'ml', 'ai']):
                categories = ['data-science']
            elif any(keyword in file_name for keyword in ['game']):
                categories = ['game']

        # Extract tags
        tags = frontmatter.get('tags', [])

        # Priority (default to 5, higher = more important)
        priority = frontmatter.get('priority', 5)

        return SkillMetadata(
            name=skill_file.name,
            description=frontmatter.get('description', ''),
            tags=tags,
            priority=priority,
            categories=categories,
            file_path=str(skill_file),
            size=len(content)
        )

    def _save_index(self):
        """Save skill index to file"""
        index_file = self.skills_dir / "skill_index.json"
        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(self.skill_index, f, indent=2, ensure_ascii=False)

    def get_relevant_skills(self, context: Dict[str, Any]) -> List[str]:
        """Get skills relevant to the current context using progressive disclosure"""

        # Extract context features
        request_type = context.get('type', 'general')
        domain = context.get('domain', '')
        tags_needed = context.get('tags', [])
        priority_threshold = context.get('priority_threshold', 3)

        relevant_skills = []

        # Step 1: Filter by category
        if 'categories' in context:
            categories = context.get('categories', [])
            for category in categories:
                if category in self.skill_index['categories']:
                    relevant_skills.extend(self.skill_index['categories'][category])

        # Step 2: Filter by tags
        if tags_needed:
            tag_matched_skills = set()
            for tag in tags_needed:
                if tag in self.skill_index['tags']:
                    tag_matched_skills.update(self.skill_index['tags'][tag])

            if relevant_skills:
                relevant_skills = list(set(relevant_skills) & tag_matched_skills)
            else:
                relevant_skills = list(tag_matched_skills)

        # Step 3: Filter by priority
        relevant_skills = [
            skill for skill in relevant_skills
            if self.skill_index['skills'][skill]['priority'] >= priority_threshold
        ]

        # Step 4: Sort by priority (higher first)
        relevant_skills.sort(
            key=lambda x: self.skill_index['skills'][x]['priority'],
            reverse=True
        )

        # Step 5: Cap at a reasonable size to avoid context overflow
        max_skills = 3  # Maximum number of skills to load
        return relevant_skills[:max_skills]

    def get_skill_content(self, skill_name: str, section: Optional[str] = None) -> str:
        """Get content from a specific skill, with optional section filtering"""
        skill_file = Path(self.skills_dir / skill_name)

        if not skill_file.exists():
            return f"Skill file not found: {skill_name}"

        content = skill_file.read_text(encoding='utf-8')

        if section:
            # Extract specific section
            section_pattern = rf'## {section}\s*\n(.*?)(?=##|\Z)'
            match = re.search(section_pattern, content, re.DOTALL)
            if match:
                return match.group(1).strip()
            else:
                return f"Section '{section}' not found in {skill_name}"

        return content

    def build_progressive_prompt(self, context: Dict[str, Any]) -> str:
        """Build prompt with progressive skill disclosure"""
        relevant_skills = self.get_relevant_skills(context)

        if not relevant_skills:
            return self.get_default_prompt()

        prompt_parts = []

        # Add general guidelines
        prompt_parts.append("## General Guidelines")
        prompt_parts.append("- Follow the best practices from relevant skills below")
        prompt_parts.append("- Use appropriate coding standards for the given domain")
        prompt_parts.append("")

        # Add relevant skills progressively
        for i, skill_name in enumerate(relevant_skills):
            skill_info = self.skill_index['skills'][skill_name]
            prompt_parts.append(f"## Skill: {skill_name}")
            prompt_parts.append(f"Priority: {skill_info['priority']}")
            prompt_parts.append(f"Categories: {', '.join(skill_info['categories'])}")
            prompt_parts.append(f"Tags: {', '.join(skill_info['tags'])}")
            prompt_parts.append("")

            # Add key sections (only the most important parts)
            key_sections = self._get_key_sections(skill_name)
            for section in key_sections:
                section_content = self.get_skill_content(skill_name, section)
                if section_content:
                    prompt_parts.append(f"### {section}")
                    prompt_parts.append(section_content)
                    prompt_parts.append("")

        # Add request-specific instructions
        if 'request' in context:
            prompt_parts.append(f"## Request: {context['request']}")

        return "\n".join(prompt_parts)

    def _get_key_sections(self, skill_name: str) -> List[str]:
        """Get key sections from a skill file"""
        # Define section priorities in Chinese
        priority_sections = [
            '编码规范',
            '最佳实践',
            '技术要求',
            '安全指南',
            'Coding Standards',
            'Best Practices',
            'Technical Requirements',
            'Security Guidelines'
        ]

        try:
            content = self.get_skill_content(skill_name)
            sections = []

            for section in priority_sections:
                section_pattern = rf'## {section}'
                if re.search(section_pattern, content):
                    sections.append(section)

            # Always add custom sections if they exist
            custom_sections = re.findall(r'## ([^\n]+)', content)
            for section in custom_sections:
                if section not in sections and section not in priority_sections:
                    sections.append(section)

            return sections[:3]  # Limit to 3 sections per skill
        except Exception as e:
            print(f"Error getting sections for {skill_name}: {e}")
            return []

    def get_default_prompt(self) -> str:
        """Get default prompt when no specific skills are relevant"""
        return """You are an expert code generator. Follow these general guidelines:

- Write clean, maintainable code
- Include proper error handling
- Use appropriate coding standards
- Add comments for complex logic
- Test your code before finalizing"""

    def list_skills(self) -> Dict[str, Any]:
        """List all available skills with metadata"""
        skills_info = {}

        for skill_name, info in self.skill_index['skills'].items():
            skills_info[skill_name] = {
                'description': info['description'],
                'priority': info['priority'],
                'categories': info['categories'],
                'tags': info['tags'],
                'size': info['size']
            }

        return skills_info

    def search_skills(self, query: str) -> List[str]:
        """Search skills by query"""
        query = query.lower()
        matching_skills = []

        for skill_name, info in self.skill_index['skills'].items():
            if (query in skill_name.lower() or
                query in info['description'].lower() or
                any(query in tag.lower() for tag in info['tags']) or
                any(query in category.lower() for category in info['categories'])):
                matching_skills.append(skill_name)

        return matching_skills