# Quick Start Guide

This guide will help you quickly get started with the `winui3-i18n` package.

## Installation

### Install from source

```bash
pip install -e .
```

### Install from PyPI (when published)

```bash
pip install winui3-i18n
```

## Verify Installation

After installation, verify that all commands are available:

```bash
resw --help
```

## Common Use Cases

### 1. Creating Resource Files

```bash
# Create a new resource file for Chinese (Simplified)
resw create zh-CN

# Create a resource file with basic resources for Japanese
resw create ja-JP --basic

# Create a resource file in a custom base path
resw create zh-TW Resources.resw --base-path MyResources
```

### 2. Adding Resources

```bash
# Add a resource to English file
resw add en-US LoginButton.Text "Login"

# Add a resource with a comment
resw add en-US LoginButton.Text "Login" --comment "Main login button"

# Add a resource to a custom base path
resw add zh-CN LoginButton.Text "登录" --base-path MyResources

# Update an existing resource
resw add en-US LoginButton.Text "Sign In" --update

# Remove a resource
resw add en-US OldButton.Text "" --remove
```

### 3. Checking for Missing Translations

```bash
# Check what's missing in Chinese compared to English
resw check en-US zh-CN

# Check multiple languages
resw check en-US "zh-CN,ja-JP,ko-KR"

# Save report to file
resw check en-US zh-CN --output report.txt

# Show detailed report
resw check en-US zh-CN --verbose
```

### 4. Converting Languages

```bash
# Convert resources from English to Chinese
resw convert en-US zh-CN

# Convert from CSV file
resw convert en-US zh-CN --csv translations.csv

# Save to custom output file
resw convert en-US ja-JP --output custom_ja-JP.resw
```

### 5. Querying Resources

```bash
# Query a specific resource across all languages
resw query LoginButton.Text

# Query specific languages
resw query LoginButton.Text --locales "en-US,zh-CN"

# Show detailed information
resw query LoginButton.Text --info

# Output in JSON format
resw query LoginButton.Text --json

# List all resources in a locale
resw query --list-resources

# Show supported locales
resw query --locale-list
```

## Complete Workflow Example

```bash
# 1. Create resource files for multiple languages
resw create en-US
resw create zh-CN --basic
resw create ja-JP

# 2. Add resources to the base language (English)
resw add en-US LoginButton.Text "Login"
resw add en-US PasswordBox.Text "Password"
resw add en-US CancelButton.Text "Cancel"
resw add en-US WelcomeLabel.Text "Welcome to our application!"

# 3. Check for missing translations
resw check en-US "zh-CN,ja-JP"

# 4. Convert resources to target languages
# (Note: You'll need to translate the values in the output file)
resw convert en-US zh-CN
resw convert en-US ja-JP

# 5. Verify translations are complete
resw check en-US "zh-CN,ja-JP" --verbose

# 6. Query resources to verify translations
resw query LoginButton.Text --locales "en-US,zh-CN,ja-JP" --info
```

## Python API Usage

You can also use the package programmatically:

```python
from winui3_i18n import (
    AddResourceManager,
    TranslationChecker,
    LanguageConverter,
    create_resw_file,
    I18nQuery
)

# Create a new resource file
create_resw_file('fr-FR', 'Resources.resw', base_path='Strings')

# Add resources
manager = AddResourceManager('en-US')
manager.add_resource('LoginButton.Text', 'Login')
manager.save()

# Check for missing translations
checker = TranslationChecker(['en-US', 'zh-CN', 'ja-JP'])
missing = checker.check_missing()
print(f"Found {len(missing)} missing translations")

# Query resources
query = I18nQuery('en-US', base_path='Strings')
resource_info = query.query_resource('LoginButton.Text', show_info=True)
print(resource_info)
```

## Tips and Best Practices

1. **Always keep a base language** (usually English) as the source of truth
2. **Use consistent naming conventions** for your resources (e.g., `ControlName.Property`)
3. **Run `resw check` regularly** to catch missing translations
4. **Backup your resource files** before making bulk changes
5. **Use the `--update` flag** when updating existing resources
6. **Consider using the `--json` output** when integrating with other tools

## Troubleshooting

### "Resource file not found" error
Ensure you've created the resource file first with `resw create`, or check your path and filename.

### Permission errors
Make sure you have write permissions to the target directory.

### Encoding issues
The package uses UTF-8 encoding. Ensure your text editor also uses UTF-8.

## Getting Help

- Use the `--help` flag with any command: `resw add --help`
- Check the main README.md file for more detailed documentation
- See the references/ directory in the source repository for in-depth guides

## Next Steps

1. Explore the documentation in the `references/` directory
2. Customize the tool to fit your workflow
3. Integrate with your build process
4. Contribute improvements to the project!
