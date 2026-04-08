import sys
import subprocess

def check_python_version(min_version):
    try:
        parts = min_version.split('.')
        required_major = int(parts[0])
        required_minor = int(parts[1])
    except (ValueError, IndexError):
        return False

    current_major = sys.version_info[0]
    current_minor = sys.version_info[1]

    if current_major > required_major:
        return True
    elif current_major == required_major and current_minor >= required_minor:
        return True
    return False

def check_tools_all_present(tools):
    for tool in tools:
        try:
            subprocess.run(['which', tool], capture_output=True, check=True)
        except (OSError, subprocess.CalledProcessError):
            return False
    return True

def check_tools_some_missing(tools):
    missing_tools = []
    for tool in tools:
        try:
            subprocess.run(['which', tool], capture_output=True, check=True)
        except (OSError, subprocess.CalledProcessError):
            missing_tools.append(tool)
    return missing_tools

def check_tools(tools):
    return check_tools_all_present(tools)

def check(tools):
    return check_tools_some_missing(tools)