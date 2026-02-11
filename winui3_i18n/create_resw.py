#!/usr/bin/env python3
"""
WinUI3 Resource File Creator
Creates new .resw files with proper XML structure
"""

import os
import xml.etree.ElementTree as ET
from datetime import datetime
import argparse


def create_resw_file(locale, filename, base_path="Strings"):
    """
    Create a new .resw file with basic structure

    Args:
        locale (str): Locale code (e.g., 'en-US', 'zh-CN')
        filename (str): Resource filename (e.g., 'Resources.resw')
        base_path (str): Base path for .resw files (default: Strings)
    """
    # Create full output path in {base_path}/{locale}/Resources.resw format
    if not filename.endswith('.resw'):
        filename += '.resw'

    # Ensure locale directory exists in base_path/
    locale_dir = os.path.join(base_path, locale)
    os.makedirs(locale_dir, exist_ok=True)

    output_path = os.path.join(locale_dir, filename)

    # Create XML structure
    root = ET.Element('root')
    root.set('xmlns:xml', 'http://www.w3.org/XML/1998/namespace')
    root.set('xml:space', 'preserve')

    # Add XML declaration
    xml_str = ET.tostring(root, encoding='utf-8', method='xml')

    # Create proper XML with declaration
    xml_content = f'<?xml version="1.0" encoding="utf-8"?>\n{xml_str.decode("utf-8")}'

    # Ensure base path exists
    os.makedirs(base_path, exist_ok=True)

    # Write the file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(xml_content)

    print(f"Created resource file: {output_path}")
    return output_path


def create_resw_with_basic_resources(locale, filename, base_path="Strings", resources=None):
    """
    Create a .resw file with basic common resources

    Args:
        locale (str): Locale code
        filename (str): Resource filename
        base_path (str): Base path for .resw files (default: Strings)
        resources (dict): Dictionary of resource name -> value pairs
    """
    if resources is None:
        # Default basic resources
        resources = {
            "AppTitle.Text": "My Application",
            "WelcomeMessage.Text": "Welcome to the application",
            "LoginButton.Text": "Login",
            "SettingsButton.Text": "Settings",
            "LoadingText.Text": "Loading...",
            "ErrorTitle.Text": "Error",
            "OKButton.Text": "OK",
            "CancelButton.Text": "Cancel"
        }

    # Create file
    output_path = create_resw_file(locale, filename, base_path)

    # Parse the XML
    tree = ET.parse(output_path)
    root = tree.getroot()

    # Add resources
    for name, value in resources.items():
        data = ET.SubElement(root, 'data')
        data.set('name', name)
        data.set('xml:space', 'preserve')

        value_elem = ET.SubElement(data, 'value')
        value_elem.text = value

    # Save the file
    tree.write(output_path, encoding='utf-8', xml_declaration=True)

    print(f"Added {len(resources)} resources to {output_path}")
    return output_path


def main():
    """Main function for create_resw command-line tool"""
    parser = argparse.ArgumentParser(description='Create WinUI3 .resw files')
    parser.add_argument('create', help='Command to execute (create)')
    parser.add_argument('locale', help='Locale code (e.g., en-US, zh-CN)')
    parser.add_argument('filename', nargs='?', default='Resources.resw', help='Resource filename (e.g., Resources.resw)')
    parser.add_argument('--base-path', default='Strings', help='Base path for .resw files (default: Strings)')
    parser.add_argument('--basic', action='store_true', help='Add basic resources')

    args = parser.parse_args()

    if args.basic:
        create_resw_with_basic_resources(args.locale, args.filename, args.base_path)
    else:
        create_resw_file(args.locale, args.filename, args.base_path)


if __name__ == "__main__":
    main()