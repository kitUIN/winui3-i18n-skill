#!/usr/bin/env python3
"""
WinUI3 Language Converter
Convert resource files between different languages
"""

import xml.etree.ElementTree as ET
import os
import argparse
import sys
from datetime import datetime
import shutil


class LanguageConverter:
    def __init__(self, source_locale, target_locale, filename="Resources.resw", base_path="Strings"):
        """
        Initialize language converter

        Args:
            source_locale (str): Source language code (e.g., 'en-US')
            target_locale (str): Target language code (e.g., 'zh-CN')
            filename (str): Resource filename (default: Resources.resw)
            base_path (str): Base path for .resw files (default: Strings)
        """
        self.source_locale = source_locale
        self.target_locale = target_locale
        self.filename = filename
        self.base_path = base_path
        self.source_resources = {}
        self.conversion_map = {}

    def load_source_resources(self):
        """
        Load source language resources using standard path format
        """
        # Create path in Strings/{locale}/Resources.resw format
        source_file = os.path.join(self.base_path, self.source_locale, self.filename)

        if not os.path.exists(source_file):
            raise FileNotFoundError(f"Source resource file not found: {source_file}")

        try:
            tree = ET.parse(source_file)
            root = tree.getroot()

            for data in root.findall('.//data'):
                name = data.get('name')
                value_elem = data.find('value')
                value = value_elem.text if value_elem is not None else ''
                self.source_resources[name] = value

        except ET.ParseError as e:
            raise ValueError(f"Error parsing XML file {source_file}: {e}")

    def create_target_file(self, output_dir="."):
        """
        Create target language resource file using standard path format

        Args:
            output_dir (str): Output directory (default: Strings)

        Returns:
            str: Path to created target file
        """
        # Create locale directory in Strings/{locale}/ format
        locale_dir = os.path.join(output_dir, self.target_locale)
        os.makedirs(locale_dir, exist_ok=True)

        # Create target file path in Strings/{locale}/Resources.resw format
        target_path = os.path.join(locale_dir, self.filename)

        # Create backup of target file if it exists
        if os.path.exists(target_path):
            backup_path = os.path.join(locale_dir, f"{self.filename}.backup")
            shutil.copy2(target_path, backup_path)
            print(f"Created backup: {backup_path}")

        # Create XML structure
        root = ET.Element('root')
        root.set('xmlns:xml', 'http://www.w3.org/XML/1998/namespace')
        root.set('xml:space', 'preserve')

        # Add source resources
        for name, value in self.source_resources.items():
            # Apply conversion map if available
            if name in self.conversion_map:
                converted_value = self.conversion_map[name]
                if converted_value and converted_value.strip():
                    value = converted_value

            data = ET.SubElement(root, 'data')
            data.set('name', name)
            data.set('xml:space', 'preserve')

            value_elem = ET.SubElement(data, 'value')
            value_elem.text = value

            # Add conversion note if converted
            if name in self.conversion_map and self.conversion_map[name]:
                comment_elem = ET.SubElement(data, 'comment')
                comment_elem.text = f"Converted from {self.source_locale} to {self.target_locale}"

        # Create complete XML
        xml_content = f'<?xml version="1.0" encoding="utf-8"?>\n{ET.tostring(root, encoding="utf-8", method="xml").decode("utf-8")}'

        # Write the file
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(xml_content)

        print(f"Created target file: {target_path}")
        return target_path

    def add_conversion_rule(self, source_text, target_text):
        """
        Add a conversion rule for specific text

        Args:
            source_text (str): Source text to match
            target_text (str): Target translation
        """
        # Convert all source resources that match the source text
        for name, value in self.source_resources.items():
            if value == source_text:
                self.conversion_map[name] = target_text
                print(f"Added conversion rule for '{name}': '{source_text}' -> '{target_text}'")

    def add_batch_conversions(self, conversions):
        """
        Add multiple conversion rules

        Args:
            conversions (list): List of (source_text, target_text) tuples
        """
        for source_text, target_text in conversions:
            self.add_conversion_rule(source_text, target_text)

    def merge_with_existing(self, output_dir=".", strategy="overwrite"):
        """
        Merge with existing target file using standard path format

        Args:
            output_dir (str): Output directory (default: Strings)
            strategy (str): Merge strategy ('overwrite', 'keep_target', 'merge')

        Returns:
            str: Path to merged file
        """
        # Create path in Strings/{locale}/Resources.resw format
        locale_dir = os.path.join(output_dir, self.target_locale)
        os.makedirs(locale_dir, exist_ok=True)
        target_file = os.path.join(locale_dir, self.filename)

        if not os.path.exists(target_file):
            return self.create_target_file(output_dir)

        # Load existing target resources
        existing_resources = {}
        try:
            tree = ET.parse(target_file)
            root = tree.getroot()

            for data in root.findall('.//data'):
                name = data.get('name')
                value_elem = data.find('value')
                value = value_elem.text if value_elem is not None else ''
                existing_resources[name] = value

        except ET.ParseError as e:
            print(f"Warning: Could not parse existing target file: {e}")
            existing_resources = {}

        # Merge based on strategy
        if strategy == "overwrite":
            # Source overwrites target
            for name, value in self.source_resources.items():
                if name in self.conversion_map and self.conversion_map[name]:
                    value = self.conversion_map[name]
                existing_resources[name] = value

        elif strategy == "keep_target":
            # Target takes precedence
            for name, value in self.source_resources.items():
                if name not in existing_resources:
                    if name in self.conversion_map and self.conversion_map[name]:
                        value = self.conversion_map[name]
                    existing_resources[name] = value

        elif strategy == "merge":
            # Keep both, new resources get appended with suffix
            for name, value in self.source_resources.items():
                if name not in existing_resources:
                    if name in self.conversion_map and self.conversion_map[name]:
                        value = self.conversion_map[name]
                    existing_resources[name] = value
                else:
                    # Keep existing, add new one with suffix
                    new_name = f"{name}.{self.target_locale}"
                    existing_resources[new_name] = value

        # Create new file with merged content
        root = ET.Element('root')
        root.set('xmlns:xml', 'http://www.w3.org/XML/1998/namespace')
        root.set('xml:space', 'preserve')

        for name, value in existing_resources.items():
            data = ET.SubElement(root, 'data')
            data.set('name', name)
            data.set('xml:space', 'preserve')

            value_elem = ET.SubElement(data, 'value')
            value_elem.text = value

        xml_content = f'<?xml version="1.0" encoding="utf-8"?>\n{ET.tostring(root, encoding="utf-8", method="xml").decode("utf-8")}'

        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(xml_content)

        print(f"Merged files using strategy: {strategy}")
        return target_file


def main():
    parser = argparse.ArgumentParser(description='Convert WinUI3 resource files between languages')
    parser.add_argument('convert', help='Command to execute (convert)')
    parser.add_argument('source_locale', help='Source language code (e.g., en-US)')
    parser.add_argument('target_locale', help='Target language code (e.g., zh-CN)')
    parser.add_argument('--filename', default='Resources.resw', help='Resource filename (default: Resources.resw)')
    parser.add_argument('--base-path', default='Strings', help='Base path for .resw files (default: Strings)')
    parser.add_argument('--output-dir', default='.', help='Output directory')
    parser.add_argument('--merge', action='store_true', help='Merge with existing target file')
    parser.add_argument('--strategy', choices=['overwrite', 'keep_target', 'merge'], default='overwrite',
                       help='Merge strategy when merging with existing file')
    parser.add_argument('--add-conversion', nargs=2, action='append', metavar=('SOURCE', 'TARGET'),
                       help='Add conversion rule: --add-conversion "Hello" "你好"')
    parser.add_argument('--backup', action='store_true', help='Create backup of existing files')

    args = parser.parse_args()

    try:
        converter = LanguageConverter(args.source_locale, args.target_locale, args.filename, args.base_path)
        converter.load_source_resources()

        # Add conversion rules if specified
        if args.add_conversion:
            converter.add_batch_conversions(args.add_conversion)

        if args.merge:
            converter.merge_with_existing(args.output_dir, args.strategy)
        else:
            converter.create_target_file(args.output_dir)

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()