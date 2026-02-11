"""
WinUI3 Resource Manager - A comprehensive tool for managing WinUI3 .resw resource files
"""

__version__ = "1.0.0"
__author__ = "WinUI3 I18N Skill Team"
__description__ = "Comprehensive WinUI3 internationalization development support"

from .add_resource import ResourceManager as AddResourceManager
from .check_missing import TranslationChecker
from .convert_language import LanguageConverter
from .create_resw import create_resw_file
from .query_resource import I18nQuery

__all__ = [
    'AddResourceManager',
    'TranslationChecker',
    'LanguageConverter',
    'create_resw_file',
    'I18nQuery',
    'main',
]

import sys
import argparse


def main():
    """
    Unified entry point for WinUI3 i18n commands.

    Usage: resw {command} [args...]
    Commands:
        add - Add/update resources in .resw files
        check - Check for missing translations
        convert - Convert resources between languages
        create - Create new .resw files
        query - Query resources across languages
    """
    parser = argparse.ArgumentParser(
        description='WinUI3 Resource Manager - Comprehensive .resw file management tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  resw add en-US LoginButton.Text "Sign In"
  resw check en-US zh-CN --verbose
  resw convert en-US zh-CN --merge
  resw create en-US Resources.resw --basic
  resw query LoginButton.Text --info
        """
    )
    parser.add_argument('command', help='Sub-command to execute (add, check, convert, create, query)')

    # Parse only the first two arguments to get the command
    args, remaining = parser.parse_known_args()

    # Dispatch to appropriate module's main function
    if args.command in ['add', 'update', 'remove', 'list', 'get', 'exists']:
        # Import and call add_resource's main
        from .add_resource import main as add_main
        # Reconstruct sys.argv with the command
        sys.argv = ['resw', args.command] + remaining
        add_main()
    elif args.command == 'check':
        from .check_missing import main as check_main
        sys.argv = ['resw', 'check'] + remaining
        check_main()
    elif args.command == 'convert':
        from .convert_language import main as convert_main
        sys.argv = ['resw', 'convert'] + remaining
        convert_main()
    elif args.command == 'create':
        from .create_resw import main as create_main
        sys.argv = ['resw', 'create'] + remaining
        create_main()
    elif args.command == 'query':
        from .query_resource import main as query_main
        sys.argv = ['resw', 'query'] + remaining
        query_main()
    else:
        print(f"Error: Unknown command '{args.command}'")
        print(f"Available commands: add, check, convert, create, query")
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
