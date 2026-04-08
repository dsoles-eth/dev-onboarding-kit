# Dev Onboarding Kit

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/devops-team/dev-onboarding-kit?style=social)](https://github.com/devops-team/dev-onboarding-kit)
[![PyPI](https://img.shields.io/pypi/v/dev-onboarding-kit?color=green)](https://pypi.org/project/dev-onboarding-kit/)

## About

**Dev Onboarding Kit** is a robust CLI tool designed to streamline and automate the local development environment setup and task assignment process for new engineering team members. Targeted at Engineering Managers and DevOps Engineers, it ensures consistency, reduces onboarding friction, and accelerates time-to-productivity by leveraging project metadata to generate context-aware tasks and environment configurations.

## Features

*   **🚀 Automated Initialization**: Instantly sets up the onboarding structure based on existing repository metadata.
*   **📝 Intelligent Task Generation**: Creates specific onboarding tasks dynamically based on code complexity metrics and project requirements.
*   **✅ Environment Validation**: Verifies that the local development environment meets all necessary prerequisites before work begins.
*   **📚 Contextual Documentation**: Automatically links relevant documentation files to onboarding tasks for easy reference.
*   **📊 Progress Tracking**: Visualizes the new hire's onboarding progress in real-time directly from the CLI.
*   **💬 Feedback Loop**: Collects and aggregates feedback from new hires to refine and improve the onboarding process over time.
*   **🔌 Export & Integration**: Seamlessly exports onboarding data to external platforms such as Jira and Notion for centralized tracking.

## Installation

Install the package via PyPI:

```bash
pip install dev-onboarding-kit
```

Ensure you have Python 3.8 or higher installed. The tool requires `click`, `jinja2`, and `pyyaml` as runtime dependencies, which are installed automatically with the package.

## Quick Start

After installation, initialize the onboarding process in your project directory:

```bash
$ dev-onboarding-kit init
```

This command scans the repository, identifies project requirements, and generates the initial onboarding checklist. You can then monitor the progress:

```bash
$ dev-onboarding-kit progress
```

## Usage

The CLI offers several subcommands to manage different aspects of the onboarding workflow.

### Initialize Onboarding
Generates the onboarding directory structure and initial tasks.
```bash
dev-onboarding-kit init --project-type backend --repo github
```

### Generate Tasks
Creates specific tasks based on codebase analysis.
```bash
dev-onboarding-kit task-gen --complexity high --output tasks.yaml
```

### Environment Check
Verifies local prerequisites (Python, Docker, Node, etc.).
```bash
dev-onboarding-kit env-check --verbose
```

### Link Documentation
Attaches relevant docs to the generated tasks.
```bash
dev-onboarding-kit doc-link --path ./docs --tasks tasks.yaml
```

### Track Progress
Displays the completion status of the onboarding checklist.
```bash
dev-onboarding-kit progress --format terminal
```

### Collect Feedback
Records new hire feedback for process improvement.
```bash
dev-onboarding