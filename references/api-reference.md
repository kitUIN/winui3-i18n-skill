# WinUI3 i18n Skill API Reference

## Command Overview

The skill provides a unified command-line interface for managing WinUI3 internationalization resources.

**Usage:**
```bash
resw <command> [args...]
```

**Available Commands:**
- `create` - Create new .resw files
- `add` - Add resources to .resw files
- `update` - Update existing resources
- `remove` - Remove resources
- `list` - List all resources
- `get` - Get specific resource value
- `exists` - Check if resource exists
- `check` - Check for missing translations
- `convert` - Convert resources between languages
- `query` - Query resources across languages

---

## create - Create Resource Files

Create new .resw resource files with proper XML structure.

**Usage:**
```bash
resw create <locale> [filename] [options]
```

**Parameters:**
- `locale`: Locale code (e.g., 'en-US', 'zh-CN')
- `filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--basic`: Add common resource templates

**Examples:**
```bash
# Create basic resource file
resw create en-US Resources.resw

# Create resource file with common resources
resw create zh-CN Resources.resw --basic

# Create with custom base path
resw create ja-JP Resources.resw --base-path ./MyStrings
```

---

## add - Add Resources

Add new resources to .resw files.

**Usage:**
```bash
resw add <locale> <name> <value> [options]
```

**Parameters:**
- `locale`: Locale code (e.g., 'en-US', 'zh-CN')
- `name`: Resource name (e.g., 'LoginButton.Text')
- `value`: Resource value
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--comment`: Add comment to resource

**Examples:**
```bash
# Add new resource
resw add en-US LoginButton.Text "Sign In"

# Add with comment
resw add en-US Settings.Title "Settings" --comment "Main settings page title"
```

---

## update - Update Resources

Update existing resources in .resw files.

**Usage:**
```bash
resw update <locale> <name> <value> [options]
```

**Parameters:**
- `locale`: Locale code
- `name`: Resource name
- `value`: New resource value
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')

**Examples:**
```bash
# Update existing resource
resw update en-US LoginButton.Text "Sign In Now"
```

---

## remove - Remove Resources

Remove resources from .resw files.

**Usage:**
```bash
resw remove <locale> <name> [options]
```

**Parameters:**
- `locale`: Locale code
- `name`: Resource name to remove
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')

**Examples:**
```bash
# Remove a resource
resw remove en-US OldButton.Text
```

---

## list - List Resources

List all resources in a .resw file.

**Usage:**
```bash
resw list <locale> [filename] [options]
```

**Parameters:**
- `locale`: Locale code
- `filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--json`: Output in JSON format

**Examples:**
```bash
# List all resources
resw list en-US Resources.resw

# List with JSON output
resw list en-US --json
```

---

## get - Get Resource Value

Get a specific resource value.

**Usage:**
```bash
resw get <locale> <name> [options]
```

**Parameters:**
- `locale`: Locale code
- `name`: Resource name
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--json`: Output in JSON format

**Examples:**
```bash
# Get resource value
resw get en-US LoginButton.Text
```

---

## exists - Check Resource Existence

Check if a resource exists.

**Usage:**
```bash
resw exists <locale> <name> [options]
```

**Parameters:**
- `locale`: Locale code
- `name`: Resource name
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--json`: Output in JSON format

**Examples:**
```bash
# Check if resource exists
resw exists en-US LoginButton.Text
```

---

## check - Check Missing Translations

Check for missing translations between language resource files.

**Usage:**
```bash
resw check <base_locale> <target_locale> [options]
```

**Parameters:**
- `base_locale`: Base language code (e.g., 'en-US')
- `target_locale`: Target language code (e.g., 'zh-CN')
- `check`: Command to execute (check)
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--output`: Output file for report
- `--verbose`: Show detailed report
- `--json`: Output in JSON format

**Examples:**
```bash
# Check missing translations
resw check en-US zh-CN

# Generate detailed report
resw check en-US ja-JP --verbose

# Save report to file
resw check en-US fr-FR --output report.txt

# Output as JSON
resw check en-US zh-CN --json
```

---

## convert - Convert Languages

Convert resource files between different languages.

**Usage:**
```bash
resw convert <source_locale> <target_locale> [options]
```

**Parameters:**
- `source_locale`: Source language code
- `target_locale`: Target language code
- `convert`: Command to execute (convert)
- `--filename`: Resource filename (default: 'Resources.resw')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--output-dir`: Output directory (default: current directory)
- `--merge`: Merge with existing target file
- `--strategy`: Merge strategy ('overwrite', 'keep_target', 'merge')
- `--add-conversion`: Add conversion rule (can be used multiple times)
- `--backup`: Create backup of existing files

**Examples:**
```bash
# Basic conversion
resw convert en-US zh-CN

# Convert with custom translations
resw convert en-US zh-CN --add-conversion "Sign In" "登录" --add-conversion "Settings" "设置"

# Merge with existing file
resw convert en-US zh-CN --merge --strategy keep_target

# Convert with backup
resw convert en-US ja-JP --backup
```

---

## query - Query Resources

Query resources across all supported languages.

**Usage:**
```bash
resw query <resource_name> [options]
resw query --list-resources
resw query --locale-list
```

**Parameters:**
- `query`: Command to execute (query)
- `resource_name`: Resource key to query (e.g., 'LoginButton.Text')
- `--base-path`: Base path for .resw files (default: 'Strings')
- `--locales`: Specify locales, comma-separated (e.g., 'en-US,zh-CN')
- `--info`: Show detailed resource information with completeness metrics
- `--json`: Output in JSON format
- `--list-resources`: List all resources and their language availability
- `--locale-list`: Show supported locales list

**Examples:**
```bash
# Query a resource across all languages
resw query LoginButton.Text

# Query specific languages
resw query LoginButton.Text --locales en-US,zh-CN

# Get detailed information
resw query LoginButton.Text --info

# Output as JSON
resw query LoginButton.Text --json

# List all resources
resw query --list-resources

# Show supported locales
resw query --locale-list
```

---

## Python API

You can also use the modules directly in Python code:

### ResourceManager (add_resource.py)

```python
from winui3_i18n import AddResourceManager

# Initialize manager
manager = AddResourceManager('en-US', 'Resources.resw', 'Strings')

# Add resource
manager.add_resource('LoginButton.Text', 'Sign In', 'Login button label')

# Get resource
value = manager.get_resource('LoginButton.Text')

# Update resource
manager.update_resource('LoginButton.Text', 'Sign In Now')

# Remove resource
manager.remove_resource('OldButton.Text')

# List all resources
resources = manager.list_resources()
for name, value, comment in resources:
    print(f"{name}: {value}")

# Check if exists
exists = manager.resource_exists('LoginButton.Text')
```

### TranslationChecker (check_missing.py)

```python
from winui3_i18n import TranslationChecker

# Initialize checker
checker = TranslationChecker('en-US', 'zh-CN', 'Resources.resw', 'Strings')
checker.load_all_resources()

# Check missing translations
result = checker.check_missing_translations()
print(f"Missing: {result['missing_count']}")
print(f"Empty: {result['empty_count']}")

# Generate report
report = checker.generate_translation_report()
print(report)
```

### LanguageConverter (convert_language.py)

```python
from winui3_i18n import LanguageConverter

# Initialize converter
converter = LanguageConverter('en-US', 'zh-CN', 'Resources.resw', 'Strings')
converter.load_source_resources()

# Add conversion rules
converter.add_conversion_rule('Sign In', '登录')
converter.add_batch_conversions([
    ('Settings', '设置'),
    ('Cancel', '取消')
])

# Create target file
converter.create_target_file('Strings')

# Merge with existing
converter.merge_with_existing('Strings', strategy='keep_target')
```

### I18nQuery (query_resource.py)

```python
from winui3_i18n import I18nQuery

# Initialize query
query = I18nQuery('Strings')

# Get supported locales
locales = query.get_supported_locales()
print(f"Supported: {locales}")

# Query resource across all locales
result = query.query_resource_all_locales('LoginButton.Text')
for locale, value in result.items():
    print(f"{locale}: {value}")

# Get detailed info
info = query.get_resource_info('LoginButton.Text')
print(f"Completeness: {info['completeness']:.1f}%")

# List all resources
all_resources = query.list_all_resources()
for resource, locales in all_resources.items():
    print(f"{resource}: {len(locales)} languages")
```

### create_resw_file (create_resw.py)

```python
from winui3_i18n import create_resw_file

# Create empty file
create_resw_file('en-US', 'Resources.resw', 'Strings')

# Or create with basic resources
from winui3_i18n.create_resw import create_resw_with_basic_resources
create_resw_with_basic_resources('en-US', 'Resources.resw', 'Strings')
```

---

## Error Handling

### Common Errors

1. **File not found**: Check file path and existence
2. **Invalid XML**: Validate XML syntax
3. **Missing permissions**: Check file permissions
4. **Invalid locale**: Verify locale code format

### Exit Codes
- `0`: Success
- `1`: General error

### Troubleshooting
- Use `--verbose` flag for detailed information (where available)
- Validate resource file structure manually
- Test with small files first

---

## Integration Examples

### CI/CD Pipeline Integration

```yaml
# GitHub Actions example
name: Validate Resources
on: [push, pull_request]

jobs:
  validate:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.8'
      - name: Check translations
        run: resw check en-US zh-CN Resources --verbose
```

### Pre-commit Hook

```bash
#!/bin/bash
# .git/hooks/pre-commit
resw check en-US zh-CN --verbose
resw check en-US ja-JP --verbose
```

---

## API Best Practices

1. **Consistent naming**: Use consistent parameter names across commands
2. **Error handling**: Provide clear error messages and exit codes
3. **Documentation**: Document all parameters and options
4. **Testing**: Test commands with various scenarios
5. **Versioning**: Maintain version compatibility
6. **Performance**: Optimize for large resource files
7. **Security**: Validate input to prevent injection attacks
