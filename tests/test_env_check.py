import pytest
import sys
import subprocess
import socket
import os
from unittest.mock import patch, MagicMock, PropertyMock

import env_check


@pytest.fixture
def mock_subprocess():
    with patch.object(subprocess, 'run') as mock_run:
        yield mock_run


@pytest.fixture
def mock_socket():
    with patch.object(socket, 'create_connection') as mock_conn:
        yield mock_conn


@pytest.fixture
def mock_platform_version():
    with patch.object(sys, 'version_info', new=(3, 9, 1)) as mock_version:
        yield mock_version


def test_check_python_version_success(mock_platform_version):
    """Test successful check for valid Python version."""
    result = env_check.check_python_version(min_version="3.8")
    assert result is True


def test_check_python_version_failure(mock_platform_version):
    """Test failure when Python version is below minimum."""
    result = env_check.check_python_version(min_version="3.10")
    assert result is False


def test_check_python_version_invalid_format(mock_platform_version):
    """Test handling of invalid version string format."""
    result = env_check.check_python_version(min_version="invalid")
    assert result is False


def test_check_tools_all_present(mock_subprocess):
    """Test verification when all required tools are installed."""
    tools = ["git", "node"]
    mock_subprocess.return_value = subprocess.CompletedProcess(args=["git"], returncode=0)
    mock_subprocess.side_effect = lambda args, **kwargs: subprocess.CompletedProcess(args=args, returncode=0 if "git" in str(args) else 0)
    
    with patch('env_check.subprocess.run', side_effect=mock_subprocess.return_value):
        missing = env_check.check_tools(tools)
    assert len(missing) == 0


def test_check_tools_some_missing(mock_subprocess):
    """Test verification when some tools are missing."""
    tools = ["git", "nonexistent_tool"]
    mock_subprocess.return_value = subprocess.CompletedProcess(args=["git"], returncode=0)
    
    def side_effect(args, **kwargs):
        if "nonexistent_tool" in str(args):
            return subprocess.CompletedProcess(args=args, returncode=1)
        return subprocess.CompletedProcess(args=args, returncode=0)
    
    with patch('env_check.subprocess.run', side_effect=side_effect):
        missing = env_check.check