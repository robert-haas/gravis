"""Template system for using HTML template files and inserting data into them."""

import importlib.resources as importlib_resources
import json as _json
import os
from pathlib import Path


def load(resource_path):
    """Load a file in the same directory as the template system module."""
    resource_package = __name__
    
    # Try using importlib_resources first
    try:
        ref = importlib_resources.files(resource_package) / resource_path
        binary_data = ref.read_bytes()
        string = binary_data.decode('utf-8')
        return string
    except (TypeError, FileNotFoundError):
        # Fallback: try to load from file system
        current_dir = Path(__file__).parent
        template_path = current_dir / resource_path
        
        if template_path.exists():
            with open(template_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            raise FileNotFoundError(f"Template file not found: {resource_path}")

def insert(template, data):
    """Insert data into a template."""
    for key, val in data.items():
        tag = '§' + key + '§'
        template = template.replace(tag, val)
    return template


def to_json(data):
    """Convert data to JSON."""
    return _json.dumps(data)
