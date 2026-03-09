# skills_analyzer.py

"""
A Python module to analyze and display various skills and capabilities.
This module demonstrates clean, efficient coding practices with proper documentation.
"""

from typing import Dict, List, Optional
import json


class SkillsAnalyzer:
    """
    A class to analyze and manage different types of skills.
    
    This class provides methods to add, retrieve, and analyze skills
    with proper error handling and input validation.
    """
    
    def __init__(self) -> None:
        """Initialize the SkillsAnalyzer with an empty skills dictionary."""
        self._skills: Dict[str, List[str]] = {}
    
    def add_skill(self, category: str, skill: str) -> None:
        """
        Add a skill to a specific category.
        
        Args:
            category: The category to add the skill to (e.g., 'programming', 'languages')
            skill: The skill name to add
            
        Raises:
            ValueError: If either category or skill is empty or None
        """
        if not category or not skill:
            raise ValueError("Category and skill must not be empty")
            
        if category not in self._skills:
            self._skills[category] = []
            
        if skill not in self._skills[category]:
            self._skills[category].append(skill)
    
    def get_skills(self, category: Optional[str] = None) -> Dict[str, List[str]] or List[str]:
        """
        Retrieve skills by category or all skills.
        
        Args:
            category: Optional category to filter skills. If None, returns all skills.
            
        Returns:
            If category is specified, returns list of skills for that category.
            If category is None, returns dictionary of all skills.
            
        Raises:
            KeyError: If specified category doesn't exist
        """
        if category is not None:
            if category not in self._skills:
                raise KeyError(f"Category '{category}' not found")
            return self._skills[category]
        return self._skills
    
    def get_categories(self) -> List[str]:
        """
        Get all available skill categories.
        
        Returns:
            List of category names
        """
        return list(self._skills.keys())
    
    def get_skill_count(self, category: Optional[str] = None) -> int:
        """
        Get the count of skills in a category or total skills.
        
        Args:
            category: Optional category to count. If None, counts all skills.
            
        Returns:
            Number of skills in specified category or total skills
            
        Raises:
            KeyError: If specified category doesn't exist
        """
        if category is not None:
            if category not in self._skills:
                raise KeyError(f"Category '{category}' not found")
            return len(self._skills[category])
        return sum(len(skills) for skills in self._skills.values())
    
    def to_json(self) -> str:
        """
        Convert skills to JSON format.
        
        Returns:
            JSON string representation of skills
        """
        return json.dumps(self._skills, indent=2)
    
    def from_json(self, json_str: str) -> None:
        """
        Load skills from JSON string.
        
        Args:
            json_str: JSON string containing skills data
            
        Raises:
            json.JSONDecodeError: If invalid JSON is provided
        """
        try:
            self._skills = json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format: {str(e)}")


def analyze_skills(skills_analyzer: SkillsAnalyzer) -> Dict[str, int]:
    """
    Analyze skills and return statistics.
    
    Args:
        skills_analyzer: SkillsAnalyzer instance to analyze
        
    Returns:
        Dictionary with analysis results including total skills,
        number of categories, and skills per category
    """
    analysis = {
        'total_skills': skills_analyzer.get_skill_count(),
        'total_categories': len(skills_analyzer.get_categories()),
        'skills_per_category': {
            category: len(skills) 
            for category, skills in skills_analyzer.get_skills().items()
        }
    }
    return analysis


# Example usage
if __name__ == "__main__":
    # Create analyzer instance
    analyzer = SkillsAnalyzer()
    
    # Add some skills
    try:
        analyzer.add_skill("programming", "Python")
        analyzer.add_skill("programming", "JavaScript")
        analyzer.add_skill("languages", "English")
        analyzer.add_skill("languages", "Mandarin")
        analyzer.add_skill("frameworks", "Django")
        
        # Demonstrate skill retrieval
        print("All skills:", analyzer.get_skills())
        print("Programming skills:", analyzer.get_skills("programming"))
        
        # Demonstrate analysis
        analysis = analyze_skills(analyzer)
        print("\nSkills Analysis:")
        print(json.dumps(analysis, indent=2))
        
        # Demonstrate JSON operations
        print("\nJSON representation:")
        print(analyzer.to_json())
        
    except (ValueError, KeyError) as e:
        print(f"Error: {str(e)}")