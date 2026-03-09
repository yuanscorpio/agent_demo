import ast
import os
import datetime
from pathlib import Path
from typing import Dict, Any, List

from agent_config import AgentConfig


class SubAgent:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.llm = self._create_llm()

    def _create_llm(self):
        model_config = self.config.get_model_config()
        provider = self.config.get_provider()

        if provider == "zhipu":
            return self._create_zhipu_llm(model_config)
        else:
            # Default to OpenAI
            return self._create_openai_llm(model_config)

    def _create_zhipu_llm(self, model_config):
        """Create Zhipu AI GLM model"""
        from langchain_community.chat_models import ChatZhipuAI

        return ChatZhipuAI(
            model=model_config.get("model_name", "glm-4"),
            api_key=model_config.get("api_key"),
            temperature=model_config.get("temperature", 0.7),
            base_url=model_config.get("base_url", "https://open.bigmodel.cn/api/paas/v4")
        )

    def _create_openai_llm(self, model_config):
        """Create OpenAI model"""
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            base_url=model_config.get("base_url"),
            api_key=model_config.get("api_key"),
            model_name=model_config.get("model_name", "gpt-4"),
            temperature=model_config.get("temperature", 0.7)
        )

    def review_code(self, code: str, file_path: str = None) -> Dict[str, Any]:
        """Review generated code and return structured feedback"""
        try:
            # Get the file name if path provided
            file_name = os.path.basename(file_path) if file_path else "unknown.py"

            # Basic code analysis
            analysis = self._basic_analysis(code)

            # Detailed review using LLM
            review_prompt = self._create_review_prompt(file_name, code, analysis)
            try:
                review_result = self.llm.invoke(review_prompt)
                review_content = review_result.content if hasattr(review_result, 'content') else str(review_result)
            except Exception as e:
                review_content = f"Code review failed: {str(e)}"

            return {
                "success": True,
                "file_name": file_name,
                "file_path": file_path,
                "basic_analysis": analysis,
                "detailed_review": review_content,
                "timestamp": datetime.datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "file_name": os.path.basename(file_path) if file_path else "unknown.py",
                "timestamp": datetime.datetime.now().isoformat()
            }

    def _basic_analysis(self, code: str) -> Dict[str, Any]:
        """Perform basic code analysis without LLM"""
        try:
            # Parse the code
            tree = ast.parse(code)

            # Count different nodes
            class_counts = {}
            function_count = 0
            class_count = 0
            line_count = len(code.splitlines())

            for node in ast.walk(tree):
                node_type = type(node).__name__
                class_counts[node_type] = class_counts.get(node_type, 0) + 1

                if isinstance(node, ast.FunctionDef):
                    function_count += 1
                elif isinstance(node, ast.ClassDef):
                    class_count += 1

            # Check for potential issues
            issues = []

            # Check for empty files
            if line_count == 0:
                issues.append("File is empty")

            # Check for missing docstrings in functions
            functions_without_docstrings = 0
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    if not (ast.get_docstring(node) or len(node.body) == 0):
                        functions_without_docstrings += 1

            if functions_without_docstrings > 0:
                issues.append(f"{functions_without_docstrings} functions lack docstrings")

            return {
                "line_count": line_count,
                "function_count": function_count,
                "class_count": class_count,
                "ast_nodes": class_counts,
                "issues": issues,
                "has_imports": len([node for node in ast.walk(tree) if isinstance(node, ast.Import)]) > 0
            }
        except SyntaxError as e:
            return {
                "syntax_error": str(e),
                "line_number": e.lineno,
                "error_type": type(e).__name__
            }
        except Exception as e:
            return {
                "analysis_error": str(e)
            }

    def _create_review_prompt(self, code: str, file_name: str, analysis: Dict[str, Any]) -> str:
        """Create prompt for detailed code review"""

        # Convert basic analysis to string
        analysis_str = "\n".join([
            f"- Line count: {analysis.get('line_count', 'N/A')}",
            f"- Functions: {analysis.get('function_count', 0)}",
            f"- Classes: {analysis.get('class_count', 0)}",
            f"- Has imports: {analysis.get('has_imports', False)}",
        ])

        if analysis.get('issues'):
            analysis_str += "\n- Issues found: " + "; ".join(analysis['issues'])

        review_template = f"""Please review the following Python code in file '{file_name}' and provide a detailed assessment.

Code:
```python
{code}
```

Basic Analysis:
{analysis_str}

Please provide a comprehensive review covering:
1. Code Quality and Readability
2. Performance and Efficiency
3. Security Considerations
4. Best Practices Compliance
5. Potential Bugs or Issues
6. Improvement Suggestions
7. Overall Assessment (Scale: 1-10)

Format your response as a structured review with clear sections and actionable recommendations."""

        return review_template

    def generate_report(self, reviews: List[Dict[str, Any]]) -> str:
        """Generate a consolidated report from multiple code reviews"""
        if not reviews:
            return "No code reviews available."

        report = "# Code Review Summary Report\n\n"
        report += f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"

        successful_reviews = [r for r in reviews if r.get("success")]
        failed_reviews = [r for r in reviews if not r.get("success")]

        report += f"## Summary\n"
        report += f"- Total files reviewed: {len(reviews)}\n"
        report += f"- Successful reviews: {len(successful_reviews)}\n"
        report += f"- Failed reviews: {len(failed_reviews)}\n\n"

        if successful_reviews:
            report += "## Detailed Reviews\n\n"
            for review in successful_reviews:
                report += f"### {review['file_name']}\n"
                if review.get('file_path'):
                    report += f"**Path:** {review['file_path']}\n"

                report += "\n**Basic Analysis:**\n"
                if "syntax_error" in review['basic_analysis']:
                    report += f"⚠️ Syntax Error: {review['basic_analysis']['syntax_error']}\n"
                elif "analysis_error" in review['basic_analysis']:
                    report += f"❌ Analysis Error: {review['basic_analysis']['analysis_error']}\n"
                else:
                    analysis = review['basic_analysis']
                    report += f"- Lines: {analysis.get('line_count', 'N/A')}\n"
                    report += f"- Functions: {analysis.get('function_count', 0)}\n"
                    report += f"- Classes: {analysis.get('class_count', 0)}\n"

                    if analysis.get('issues'):
                        report += "- Issues: " + "; ".join(analysis['issues']) + "\n"

                report += "\n**Detailed Review:**\n"
                report += f"{review['detailed_review']}\n\n"
                report += f"***\n\n"

        if failed_reviews:
            report += "## Failed Reviews\n\n"
            for review in failed_reviews:
                report += f"### {review['file_name']}\n"
                report += f"❌ Error: {review['error']}\n\n"

        return report