#!/usr/bin/env python3
"""
WinUI3 Resource Manager
Add, update, and remove resources from .resw files
"""

import xml.etree.ElementTree as ET
import os
import argparse
import sys


class ResourceManager:
    def __init__(self, locale, filename="Resources.resw", base_path="Strings"):
        """Initialize resource manager with locale and standard path format"""
        # Create path in Strings/{locale}/Resources.resw format
        locale_dir = os.path.join(base_path, locale)
        if not filename.endswith('.resw'):
            filename += '.resw'

        self.resw_path = os.path.join(locale_dir, filename)

        if not os.path.exists(self.resw_path):
            raise FileNotFoundError(f"Resource file not found: {self.resw_path}")

        # Parse the XML file
        self.tree = ET.parse(self.resw_path)
        self.root = self.tree.getroot()

    def add_resource(self, name, value, comment=""):
        """
        Add a new resource to the file

        Args:
            name (str): Resource name (e.g., "LoginButton.Text")
            value (str): Resource value
            comment (str): Optional comment for the resource
        """
        # Check if resource already exists
        existing = self.root.find(f".//data[@name='{name}']")
        if existing is not None:
            # Update existing resource
            value_elem = existing.find('value')
            if value_elem is not None:
                value_elem.text = value
                print(f"Updated resource: {name}")
            else:
                return False
        else:
            # Add new resource
            data = ET.SubElement(self.root, 'data')
            data.set('name', name)
            data.set('xml:space', 'preserve')

            value_elem = ET.SubElement(data, 'value')
            value_elem.text = value

            # Add comment if provided
            if comment:
                comment_elem = ET.SubElement(data, 'comment')
                comment_elem.text = comment

            print(f"Added resource: {name}")

        # Save the file
        self.tree.write(self.resw_path, encoding='utf-8', xml_declaration=True)
        return True

    def get_resource(self, name):
        """
        Get resource value by name

        Args:
            name (str): Resource name

        Returns:
            str: Resource value or None if not found
        """
        data = self.root.find(f".//data[@name='{name}']")
        if data is not None:
            value_elem = data.find('value')
            return value_elem.text if value_elem is not None else None
        return None

    def update_resource(self, name, new_value):
        """
        Update existing resource value

        Args:
            name (str): Resource name
            new_value (str): New value

        Returns:
            bool: True if updated, False if not found
        """
        data = self.root.find(f".//data[@name='{name}']")
        if data is not None:
            value_elem = data.find('value')
            if value_elem is not None:
                value_elem.text = new_value
                self.tree.write(self.resw_path, encoding='utf-8', xml_declaration=True)
                print(f"Updated resource: {name}")
                return True
        return False

    def remove_resource(self, name):
        """
        Remove resource by name

        Args:
            name (str): Resource name

        Returns:
            bool: True if removed, False if not found
        """
        data = self.root.find(f".//data[@name='{name}']")
        if data is not None:
            self.root.remove(data)
            self.tree.write(self.resw_path, encoding='utf-8', xml_declaration=True)
            print(f"Removed resource: {name}")
            return True
        return False

    def list_resources(self):
        """
        List all resources in the file

        Returns:
            list: List of (name, value, comment) tuples
        """
        resources = []
        for data in self.root.findall('.//data'):
            name = data.get('name')
            value_elem = data.find('value')
            value = value_elem.text if value_elem is not None else ''
            comment_elem = data.find('comment')
            comment = comment_elem.text if comment_elem is not None else ''
            resources.append((name, value, comment))
        return resources

    def resource_exists(self, name):
        """
        Check if resource exists

        Args:
            name (str): Resource name

        Returns:
            bool: True if exists, False otherwise
        """
        return self.root.find(f".//data[@name='{name}']") is not None


def main():
    parser = argparse.ArgumentParser(description='Add/Update resources in .resw files')
    parser.add_argument('command', help='Command to execute (add, update, remove, list, get, exists)')
    parser.add_argument('locale', help='Locale code (e.g., en-US, zh-CN)')
    parser.add_argument('name', help='Resource name (e.g., LoginButton.Text)')
    parser.add_argument('value', help='Resource value', nargs='?')
    parser.add_argument('--filename', default='Resources.resw', help='Resource filename (default: Resources.resw)')
    parser.add_argument('--base-path', default='Strings', help='Base path for .resw files (default: Strings)')
    parser.add_argument('--comment', help='Add comment to resource')
    parser.add_argument('--json', action='store_true', help='Output in JSON format')

    args = parser.parse_args()

    try:
        # Handle command-based execution
        if args.command == 'add':
            if not args.value:
                print("Error: 'value' is required for add command")
                sys.exit(1)
            manager = ResourceManager(args.locale, args.filename, args.base_path)
            success = manager.add_resource(args.name, args.value, args.comment)
            if not success:
                print("Failed to add resource")
        elif args.command == 'update':
            if not args.value:
                print("Error: 'value' is required for update command")
                sys.exit(1)
            manager = ResourceManager(args.locale, args.filename, args.base_path)
            success = manager.update_resource(args.name, args.value)
            if not success:
                print(f"Resource not found: {args.name}")
        elif args.command == 'remove':
            manager = ResourceManager(args.locale, args.filename, args.base_path)
            success = manager.remove_resource(args.name)
            if not success:
                print(f"Resource not found: {args.name}")
        elif args.command == 'list':
            manager = ResourceManager(args.locale, args.filename, args.base_path)
            resources = manager.list_resources()
            if args.json:
                import json
                json_data = [{"name": name, "value": value, "comment": comment} for name, value, comment in resources]
                print(json.dumps(json_data, ensure_ascii=False, indent=2))
            else:
                print(f"\nResources in {manager.resw_path}:")
                print("-" * 60)
                for name, value, comment in resources:
                    print(f"{name}: {value}")
                    if comment:
                        print(f"  Comment: {comment}")
                    print()
        elif args.command == 'get':
            manager = ResourceManager(args.locale, args.filename, args.base_path)
            value = manager.get_resource(args.name)
            if args.json:
                import json
                print(json.dumps({"name": args.name, "value": value}, ensure_ascii=False, indent=2))
            elif value is not None:
                print(f"{args.name}: {value}")
            else:
                print(f"Resource not found: {args.name}")
        elif args.command == 'exists':
            manager = ResourceManager(args.locale, args.filename, args.base_path)
            exists = manager.resource_exists(args.name)
            if args.json:
                import json
                print(json.dumps({"name": args.name, "exists": exists}, ensure_ascii=False, indent=2))
            else:
                print(f"Resource '{args.name}' exists: {exists}")
        else:
            print(f"Unknown command: {args.command}")
            sys.exit(1)

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ET.ParseError as e:
        print(f"Error parsing XML file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()