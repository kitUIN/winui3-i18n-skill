#!/usr/bin/env python3
"""
WinUI3 Translation Checker
Check for missing translations between language resource files
"""

import xml.etree.ElementTree as ET
import os
import argparse
import sys
from collections import defaultdict


class TranslationChecker:
    def __init__(self, base_locale, target_locale, filename="Resources.resw", base_path="Strings"):
        """
        Initialize translation checker

        Args:
            base_locale (str): Base language (e.g., 'en-US')
            target_locale (str): Target language (e.g., 'zh-CN')
            filename (str): Resource filename (default: Resources.resw)
            base_path (str): Base path for .resw files (default: Strings)
        """
        self.base_locale = base_locale
        self.target_locale = target_locale
        self.filename = filename
        self.base_path = base_path
        self.base_resources = {}
        self.target_resources = {}

    def load_resources(self, locale):
        """
        Load resources from .resw file using standard path format

        Args:
            locale (str): Locale code

        Returns:
            dict: Dictionary of resource_name -> value
        """
        resources = {}
        # Create path in Strings/{locale}/Resources.resw format
        file_path = os.path.join(self.base_path, locale, self.filename)

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Resource file not found: {file_path}")

        try:
            tree = ET.parse(file_path)
            root = tree.getroot()

            for data in root.findall('.//data'):
                name = data.get('name')
                value_elem = data.find('value')
                value = value_elem.text if value_elem is not None else ''
                resources[name] = value

        except ET.ParseError as e:
            raise ValueError(f"Error parsing XML file {file_path}: {e}")

        return resources

    def load_all_resources(self):
        """
        Load both base and target resources using standard path format
        """
        # Load base resources
        base_file = os.path.join(self.base_path, self.base_locale, self.filename)
        if not os.path.exists(base_file):
            raise FileNotFoundError(f"Base resource file not found: {base_file}")

        self.base_resources = self.load_resources(self.base_locale)

        # Load target resources
        target_file = os.path.join(self.base_path, self.target_locale, self.filename)
        if os.path.exists(target_file):
            self.target_resources = self.load_resources(self.target_locale)
        else:
            print(f"Warning: Target file not found: {target_file}")
            self.target_resources = {}

    def check_missing_translations(self):
        """
        Check for missing translations

        Returns:
            dict: Dictionary with missing and empty translations
        """
        missing = []
        empty = []
        extra_in_target = []

        # Check missing translations
        for name, base_value in self.base_resources.items():
            if name not in self.target_resources:
                missing.append({
                    'name': name,
                    'base_value': base_value,
                    'target_value': None
                })
            elif not self.target_resources[name].strip():
                empty.append({
                    'name': name,
                    'base_value': base_value,
                    'target_value': self.target_resources[name]
                })

        # Check for extra resources in target
        for name, target_value in self.target_resources.items():
            if name not in self.base_resources:
                extra_in_target.append({
                    'name': name,
                    'base_value': None,
                    'target_value': target_value
                })

        return {
            'missing': missing,
            'empty': empty,
            'extra': extra_in_target,
            'base_count': len(self.base_resources),
            'target_count': len(self.target_resources),
            'missing_count': len(missing),
            'empty_count': len(empty),
            'extra_count': len(extra_in_target)
        }

    def generate_translation_report(self):
        """
        Generate a comprehensive translation report

        Returns:
            str: Formatted report
        """
        result = self.check_missing_translations()

        report = []
        report.append(f"Translation Check Report")
        report.append(f"========================")
        report.append(f"Base Language: {self.base_locale}")
        report.append(f"Target Language: {self.target_locale}")
        report.append("")

        # Summary
        report.append("Summary:")
        report.append(f"Base resources: {result['base_count']}")
        report.append(f"Target resources: {result['target_count']}")
        report.append(f"Missing translations: {result['missing_count']}")
        report.append(f"Empty translations: {result['empty_count']}")
        report.append(f"Extra resources in target: {result['extra_count']}")
        report.append("")

        # Missing translations
        if result['missing']:
            report.append("Missing Translations:")
            report.append("-" * 40)
            for item in result['missing']:
                report.append(f"Name: {item['name']}")
                report.append(f"Base ({self.base_locale}): {item['base_value']}")
                report.append(f"Target ({self.target_locale}): {'MISSING' if item['target_value'] is None else item['target_value']}")
                report.append("")

        # Empty translations
        if result['empty']:
            report.append("Empty Translations:")
            report.append("-" * 40)
            for item in result['empty']:
                report.append(f"Name: {item['name']}")
                report.append(f"Base ({self.base_locale}): {item['base_value']}")
                report.append(f"Target ({self.target_locale}): [EMPTY]")
                report.append("")

        # Extra resources
        if result['extra']:
            report.append("Extra Resources in Target:")
            report.append("-" * 40)
            for item in result['extra']:
                report.append(f"Name: {item['name']}")
                report.append(f"Target ({self.target_locale}): {item['target_value']}")
                report.append(f"Note: This resource exists in target but not in base")
                report.append("")

        return "\n".join(report)


def main():
    parser = argparse.ArgumentParser(description='Check for missing translations between language resource files')
    parser.add_argument('check', help='Command to execute (check)')
    parser.add_argument('base_locale', help='Base language code (e.g., en-US)')
    parser.add_argument('target_locale', help='Target language code (e.g., zh-CN)')
    parser.add_argument('--filename', default='Resources.resw', help='Resource filename (default: Resources.resw)')
    parser.add_argument('--base-path', default='Strings', help='Base path for .resw files (default: Strings)')
    parser.add_argument('--output', help='Output file for report')
    parser.add_argument('--verbose', action='store_true', help='Show detailed report')
    parser.add_argument('--json', action='store_true', help='Output in JSON format')

    args = parser.parse_args()

    try:
        checker = TranslationChecker(args.base_locale, args.target_locale, args.filename, args.base_path)
        checker.load_all_resources()

        if args.verbose:
            report = checker.generate_translation_report()
            print(report)
        else:
            result = checker.check_missing_translations()
            if args.json:
                import json
                print(json.dumps(result, ensure_ascii=False, indent=2))
            else:
                print(f"Missing translations: {result['missing_count']}")
                print(f"Empty translations: {result['empty_count']}")
                print(f"Extra resources in target: {result['extra_count']}")

        # Save to file if specified
        if args.output:
            if args.verbose:
                report = checker.generate_translation_report()
            else:
                result = checker.check_missing_translations()
                report = f"Missing: {result['missing_count']}, Empty: {result['empty_count']}, Extra: {result['extra_count']}"

            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"Report saved to: {args.output}")

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()