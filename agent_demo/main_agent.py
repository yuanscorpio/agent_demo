import os
import datetime
from pathlib import Path
from typing import Any, Dict

from langchain_core.messages import SystemMessage
from langchain_core.tools import Tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from typing import Any

from agent_config import AgentConfig


class MainAgent:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.llm = self._create_llm()
        self.agent_executor = self._create_agent()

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
            temperature=model_config.get("temperature", 0.7),
            model_kwargs={"response_format": {"type": "json_object"}}
        )

    def _create_agent(self):
        # For now, we'll return the LLM directly since AgentExecutor has compatibility issues
        return self.llm

    def _save_code(self, code: str, filename: str = None) -> str:
        """Save code to output directory and return file path"""
        output_dir = self.config.get_output_dir()

        if filename is None:
            # Generate timestamp-based filename
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"generated_code_{timestamp}.py"

        # Ensure .py extension
        if not filename.endswith('.py'):
            filename += '.py'

        file_path = os.path.join(output_dir, filename)

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(code)
            return f"Code saved to: {file_path}"
        except Exception as e:
            return f"Error saving code: {str(e)}"

    def generate_code(self, request: str, context: Dict[str, Any] = None) -> dict[str, Any]:
        """Generate code based on user request with progressive skills"""
        try:
            provider = self.config.get_provider()
            output_dir = self.config.get_output_dir()

            # Build context for progressive skills
            if context is None:
                context = {
                    "type": "general",
                    "request": request,
                    "priority_threshold": 5
                }

            # Build system prompt with progressive skills
            base_system_prompt = f"""You are an expert Python code generator. Your task is to generate clean, efficient, and well-documented Python code based on user requirements.

Please follow the relevant guidelines from the skills below and generate Python code wrapped in a markdown code block with the filename at the top.

Request: {request}

"""

            # Add progressive skills prompt
            progressive_skills = self.config.get_progressive_skills_prompt(context)
            base_system_prompt += progressive_skills

            if provider == "zhipu":
                # For Zhipu AI, direct invocation
                result = self.llm.invoke(base_system_prompt)
                code_content = self._extract_code_from_response(result.content)
                filename = self._save_code_direct(code_content, output_dir)
            else:
                # For OpenAI and compatible APIs
                input_with_save = f"{request}\n\nPlease save the generated code using the save_code tool."
                result = self.agent_executor.invoke({
                    "input": input_with_save
                })
                code_content = str(result)
                filename = self._get_latest_file(output_dir, ".py")

            # Get skills used for logging
            skills_used = self.config.get_skills_manager().get_relevant_skills(context)

            return {
                "success": True,
                "result": code_content,
                "file_path": filename,
                "request": request,
                "skills_used": skills_used,
                "context": context
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "request": request
            }

    def _extract_code_from_response(self, response: str) -> str:
        """Extract code from LLM response"""
        # Simple extraction - look for code blocks
        if "```python" in response:
            start = response.find("```python") + 9
            end = response.find("```", start)
            return response[start:end].strip()
        elif "```" in response:
            start = response.find("```") + 3
            end = response.find("```", start)
            return response[start:end].strip()
        return response

    def _save_code_direct(self, code: str, output_dir: str) -> str:
        """Save code directly and return file path"""
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"generated_code_{timestamp}.py"
        file_path = os.path.join(output_dir, filename)

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(code)
            return file_path
        except Exception as e:
            return f"Error saving code: {str(e)}"

    def _get_latest_file(self, directory: str, extension: str = None) -> str:
        """Get the most recently created file in directory"""
        try:
            files = [f for f in os.listdir(directory) if extension is None or f.endswith(extension)]
            if files:
                files.sort(key=lambda x: os.path.getctime(os.path.join(directory, x)))
                return os.path.join(directory, files[-1])
            return None
        except Exception:
            return None