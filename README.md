# WinUI3 I18N - WinUI3 Internationalization Manager

Comprehensive WinUI3 internationalization development support with .resw file management, multi-language resource handling, and localization utilities.

## Installation

### From Source

```bash
pip install -e .
```

### From PyPI (when published)

```bash
pip install winui3-i18n
```

## Features

- **.resw File Management**: Create, modify, and validate XML resource files
- **Multi-Language Support**: Support for standard .NET locale codes (en-US, zh-CN, ja-JP, etc.)
- **Cross-Language Resource Query**: Query resources across multiple languages
- **Translation Quality Assurance**: Check for missing translations and validate resource files
- **Language Conversion**: Convert resources between different languages
- **Resource Backup and Restore**: Maintain resource file integrity

## Available Commands

After installation, the following command-line tools will be available:

### `resw add` - Add/Update Resources

Add, update, and remove resources from .resw files.

```bash
resw add <locale> <name> <value> [options]

# Examples:
resw add en-US LoginButton.Text "Login"
resw add zh-CN LoginButton.Text "登录" -p Strings -f Resources.resw
resw add en-US OldResource.Text "" -r
```

### `resw check` - Check Missing Translations

Check for missing translations across languages.

```bash
resw check <base_locale> <target_locales> [options]

# Examples:
resw check en-US zh-CN,ja-JP
resw check en-US "zh-CN,ko-KR,de-FR" -p Strings -f Resources.resw
```

### `resw convert` - Convert Languages

Convert resources between different languages.

```bash
resw convert <source_locale> <target_locale> [options]

# Examples:
resw convert en-US zh-CN
resw convert en-US ja-JP -c translations.csv -o converted_ja-JP.resw
```

### `resw create` - Create RESW Files

Create new .resw files with proper XML structure.

```bash
resw create <locale> [options]

# Examples:
resw create zh-CN
resw create ja-JP -p Strings -f Resources.resw -n "WinUI3 Application"
```

### `resw query` - Query Resources

Query resources across multiple languages with various output options.

```bash
resw query <locale> [options]

# Examples:
resw query en-US
resw query zh-CN -n "Login" -o table
resw query en-US -e json > output.json
resw query "en-US,zh-CN" -m
```

## Usage Examples

### Complete Workflow

```bash
# 1. Create new resource files
resw create zh-CN
resw create ja-JP

# 2. Add resources to English file
resw add en-US LoginButton.Text "Login"
resw add en-US PasswordBox.Text "Password"
resw add en-US CancelButton.Text "Cancel"

# 3. Check for missing translations
resw check en-US "zh-CN,ja-JP"

# 4. Convert resources to target languages
resw convert en-US zh-CN
resw convert en-US ja-JP

# 5. Query resources
resw query "en-US,zh-CN,ja-JP" -m -o table
```

## Default Directory Structure

The tools use the standard WinUI3 resource directory structure by default:

```
YourProject/
└── Strings/
    ├── en-US/
    │   └── Resources.resw
    ├── zh-CN/
    │   └── Resources.resw
    └── ja-JP/
        └── Resources.resw
```

You can override the default path using the `-p` (path) and `-f` (filename) options.

## Python API

You can also use the package as a Python module:

```python
from winui3_i18n import ResourceManager, TranslationChecker

# Add resources
manager = ResourceManager('en-US')
manager.add_resource('LoginButton.Text', 'Login')
manager.save()

# Check missing translations
checker = TranslationChecker(['en-US', 'zh-CN'])
missing = checker.check_missing()
print(f"Missing translations: {len(missing)}")
```

## Supported Languages

The package supports standard .NET locale codes including:

- English (en-US)
- Chinese (Simplified: zh-CN, Traditional: zh-TW)
- Japanese (ja-JP)
- Korean (ko-KR)
- German (de-DE)
- French (fr-FR)
- Spanish (es-ES)
- Italian (it-IT)
- Russian (ru-RU)
- Portuguese (pt-BR)
- Arabic (ar-SA)

## Documentation

For detailed API documentation, best practices, and troubleshooting, see the `references/` directory in the source repository.

## Requirements

- Python 3.7 or higher
- No external dependencies (uses only standard library)

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Support

For issues and questions, please use the [GitHub Issues](https://github.com/yourusername/winui3-i18n-skill/issues) page.
