# Langchain Agent Demo

A Python application that demonstrates the use of Langchain agents for code generation and code review. The application includes a main agent for generating Python code and a sub-agent for reviewing the generated code.

## Features

- **Main Agent**: Generates Python code based on user requirements using Langchain
- **Sub-Agent**: Reviews generated code for quality, errors, and best practices
- **Skills Integration**: Custom coding guidelines can be provided through a skills file
- **Configurable Models**: Supports OpenAI-compatible APIs with customizable parameters
- **Interactive CLI**: User-friendly command-line interface

## Directory Structure

```
D:\ai_study\agent_demo\
├── config.json              # Model configuration file
├── main.py                  # Application entry point
├── agent_config.py          # Configuration management
├── main_agent.py            # Main Agent (code generation)
├── sub_agent.py             # Sub-Agent (code review)
├── skills/
│   └── SKILL.md             # Skills file (custom guidelines)
├── generated_code/          # Generated code output directory
└── requirements.txt         # Dependencies
```

## Installation

1. **Create the project directory**:
   ```bash
   mkdir -p "D:\ai_study\agent_demo\skills"
   mkdir -p "D:\ai_study\agent_demo\generated_code"
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API settings** in `config.json`:
   ```json
   {
     "model": {
       "base_url": "https://api.openai.com/v1",
       "api_key": "your-api-key-here",
       "model_name": "gpt-4",
       "temperature": 0.7
     },
     "paths": {
       "output_dir": "D:\\ai_study\\agent_demo\\generated_code",
       "skills_dir": "D:\\ai_study\\agent_demo\\skills"
     }
   }
   ```

## Usage

### Running the Application

```bash
python main.py
```

### Main Menu Options

1. **Generate Code**: Enter a code generation request
2. **Review Code**: Review a specific generated file
3. **View Generated Files**: List all generated Python files
4. **View Skills File**: Display the current skills/guidelines
5. **Settings**:
   - Test API connection
   - Regenerate skills file
   - Clear output directory
6. **Exit**: Exit the application

### Example Workflow

1. Run the application: `python main.py`
2. Select option 1 (Generate Code)
3. Enter your request: "Write a Fibonacci sequence function"
4. Wait for code generation
5. Review the generated code (optional)
6. Check the output directory for the generated file

## Configuration

### API Configuration

Edit `config.json` to configure your API settings:

- `provider`: Model provider ("zhipu" for Zhipu AI, "openai" for OpenAI)
- `base_url`: Your API endpoint
- `api_key`: Your API key
- `model_name`: The model to use (e.g., "glm-4" for Zhipu AI)
- `temperature`: Controls randomness (0.0 to 1.0)

#### Zhipu AI Configuration
```json
{
  "model": {
    "provider": "zhipu",
    "api_key": "your-zhipu-api-key-here",
    "model_name": "glm-4",
    "temperature": 0.7,
    "base_url": "https://open.bigmodel.cn/api/paas/v4"
  }
}
```

### Custom Skills

The application supports multiple skill files in the `skills/` directory:

#### Default Skill File
- `skills/SKILL.md` - Main skill file (used by default)

#### Additional Skills
- `skills/python_basic.md` - Python development guidelines
- `skills/web_development.md` - Web development patterns
- `skills/data_science.md` - Data science practices
- `skills/game_development.md` - Game development standards
- `skills/custom/` - User-specific skills

#### Managing Skills
1. **View skills**: Run the application and select "View skills file"
2. **Switch skills**: Use "Manage skills" to switch between different skill sets
3. **Create skills**: Use "Manage skills" → "Create new skill"
4. **Edit skills**: Modify existing skill files directly

#### Example Skill Structure
```markdown
# My Project Skills

## Domain-Specific Rules
- [Guidelines specific to your project]

## Code Patterns
- [Common patterns to use]
- [Anti-patterns to avoid]

## Libraries and Frameworks
- [Specific library usage guidelines]
```

## Key Components

### Main Agent (`main_agent.py`)

- Uses Langchain's AgentExecutor
- Implements code generation with save functionality
- Integrates skills file into system prompt
- Handles file creation with timestamps

### Sub-Agent (`sub_agent.py`)

- Performs basic code analysis (AST parsing)
- Conducts detailed code review using LLM
- Generates structured review reports
- Supports batch reviewing of multiple files

### Configuration (`agent_config.py`)

- Manages application configuration
- Handles file paths and directory creation
- Loads skills file content

## Testing the Application

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API settings** in `config.json`

3. **Test with a simple request**:
   - Run: `python main.py`
   - Select "Generate Code"
   - Enter: "Write a Fibonacci sequence function"

4. **Verify output**:
   - Check `generated_code` directory for the file
   - Review the generated code

## Troubleshooting

### Common Issues

1. **API Connection Failed**
   - Check your API key in `config.json`
   - Verify the base URL is correct
   - Ensure you have network access
   - For Zhipu AI, check if you're using the correct endpoint

2. **Zhipu AI Specific**
   - Use provider: "zhipu" in config
   - Set base_url to "https://open.bigmodel.cn/api/paas/v4"
   - Model name should be "glm-4" or compatible models

2. **Skills File Not Found**
   - The application will create a sample file automatically
   - Edit `skills/SKILL.md` to customize guidelines

3. **Permission Errors**
   - Ensure you have write permissions to the output directory
   - Check that the directory exists

### Error Messages

- "Config file not found": Make sure `config.json` exists in the correct location
- "Could not read skills file": Check file permissions and path
- "Syntax Error in code": The generated code has Python syntax issues

## License

This project is for educational and demonstration purposes.