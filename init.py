import click
from jinja2 import Environment, FileSystemLoader, TemplateError
import yaml
from pathlib import Path
from typing import Any, Dict, List, Optional
import logging
import os
import sys

# Configure logging to stderr for CLI usage
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s',
    stream=sys.stderr
)


def get_repo_metadata_path(root: Path) -> Optional[Path]:
    """
    Locates the repository metadata file.

    Checks for 'repo_config.yaml', 'onboarding.yaml', or '.dev_onboarding.yaml'
    in the specified root directory.

    Args:
        root: The path to the repository root directory.

    Returns:
        The path to the metadata file if found, None otherwise.
    """
    candidate_files = [
        'repo_config.yaml',
        'onboarding.yaml',
        '.dev_onboarding.yaml'
    ]
    
    for filename in candidate_files:
        candidate_path = root / filename
        if candidate_path.exists():
            return candidate_path
            
    return None


def load_metadata(path: Path) -> Dict[str, Any]:
    """
    Loads repository metadata from a YAML file.

    Args:
        path: The path to the YAML configuration file.

    Returns:
        A dictionary containing the parsed configuration data.
        
    Raises:
        click.ClickException: If the file cannot be read or parsed.
    """
    try:
        if not path.is_file():
            raise click.ClickException(f"Metadata file not found: {path}")
            
        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()
            
        return yaml.safe_load(content) or {}
        
    except yaml.YAMLError as e:
        raise click.ClickException(f"YAML parsing error in {path}: {e}")
    except OSError as e:
        raise click.ClickException(f"IO error reading {path}: {e}")


def get_jinja_environment() -> Environment:
    """
    Initializes and returns a Jinja2 environment for template rendering.

    Returns:
        A configured Jinja2 Environment instance.
    """
    # Define a simple template context
    return Environment(
        loader=FileSystemLoader(str(Path(__file__).parent / 'templates')),
        autoescape=True,
        trim_blocks=True,
        lstrip_blocks=True
    )


def render_onboarding_template(template_name: str, context: Dict[str, Any]) -> str:
    """
    Renders a Jinja2 template with the provided context data.

    Args:
        template_name: The base filename of the template (e.g., 'task_list.md').
        context: Dictionary of data to inject into the template.

    Returns:
        The rendered string content.
        
    Raises:
        click.ClickException: If the template is missing or rendering fails.
    """
    env = get_jinja_environment()
    try:
        # Attempt to load from custom templates directory if it exists
        template = env.get_template(template_name)
    except TemplateError:
        # Fallback to hardcoded templates if not found in filesystem loader
        if template_name == 'task_list.md':
            template_str = """
# Onboarding Tasks for {{ name }}

## Prerequisites
- Docker installed
- Git installed
- Access to internal repositories

## Setup Steps
1. Clone repo
2. Run `init`
3. Check tasks

{{ tasks | join("\n") }}
"""
            template = env.from_string(template_str)
        else:
            raise click.ClickException(f"Template '{template_name}' not found.")

    return template.render(context)


def ensure_directory_exists(dir_path: Path) -> None:
    """
    Creates a directory if it does not exist.

    Args:
        dir_path: The path of the directory to ensure exists.
    """
    try:
        dir_path.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise click.ClickException(f"Failed to create directory {dir_path}: {e}")


def generate_task_list_file(target_dir: Path, task_list: List[Dict[str, Any]]) -> Path:
    """
    Generates a specific YAML file tracking task assignments.

    Args:
        target_dir: The directory where the file will be saved.
        task_list: List of task dictionaries.

    Returns:
        The path to the generated file.
    """
    output_path = target_dir / 'tasks.yml'
    ensure_directory_exists(target_dir)

    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(task_list, f, default_flow_style=False, sort_keys=False)
            
        return output_path
    except OSError as e:
        raise click.ClickException(f"Failed to write task list to {output_path}: {e}")


def initialize_onboarding_structure(root_dir: Path, metadata: Dict[str, Any]) -> Dict[str, str]:
    """
    Performs the core initialization of the onboarding kit.

    Creates necessary directories, renders templates, and tracks assignments.
    This function assumes 'metadata' contains a 'tasks' or 'setup' key.

    Args:
        root_dir: The target directory for initialization.
        metadata: The loaded repository configuration data.

    Returns:
        A dictionary mapping file types to their created paths.
    """
    results = {}
    user_name = metadata.get('new_member', 'Developer')
    tasks = metadata.get('tasks', [])