---
name: winui3-i18n-skill
description: Comprehensive WinUI3 internationalization development support with .resw file management, multi-language resource handling, and localization utilities
---

---

# WinUI3 Internationalization (i18n) Skill

## Quick Start

The WinUI3 i18n skill helps you manage localization resources for WinUI3 applications. It provides tools to work with .resw files, handle multiple languages, and maintain consistent translations across your app.

### Basic Usage

```bash
# Create new resource files with standard path format Strings/{locale}/Resources.resw
resw create en-US Resources.resw
resw create zh-CN Resources.resw --basic

# Add new strings to existing files using locale-based path
resw add en-US LoginButton.Text "Sign In"
resw add zh-CN LoginButton.Text "登录"

# Query single resource key across all languages
resw query LoginButton.Text
resw query LoginButton.Text --locales en-US,zh-CN --json

# Convert language resources
resw convert en-US zh-CN --filename Resources.resw

# Check missing translations
resw check en-US zh-CN --verbose
```

## Core Features

### 1. .resw File Management
- Create and modify .resw files using standard path format Strings/{locale}/Resources.resw
- Add, update, and remove resource strings
- Validate XML structure and format
- Backup and restore resource files

### 2. Multi-Language Support
- Support for standard .NET locales (en-US, zh-CN, ja-JP, etc.)
- Batch operations across multiple languages
- Translation completeness checking
- Language-specific validation rules

### 3. Resource Processing
- Extract strings from source code
- Compare resource files between languages
- Merge translations from external sources
- Generate resource files from templates

### 4. Cross-Language Resource Query
- Query single resource keys across all supported languages
- Get detailed translation information and completeness metrics
- Support for JSON output and custom language filtering
- List all resources and their language availability

### 5. Quality Assurance
- Validate resource names and values
- Check for missing or empty translations
- Detect duplicate resource entries
- Verify XML syntax and encoding

## File Structure

WinUI3 uses XML-based .resw files with the following structure:

```xml
<?xml version="1.0" encoding="utf-8"?>
<root>
  <data name="LoginButton.Text" xml:space="preserve">
    <value>Sign In</value>
  </data>
  <data name="WelcomeMessage.Text" xml:space="preserve">
    <value>Welcome to the application</value>
  </data>
</root>
```

## Supported Languages

The skill supports standard .NET locale codes:
- **en-US**: English (United States)
- **zh-CN**: Chinese (Simplified)
- **zh-TW**: Chinese (Traditional)
- **ja-JP**: Japanese
- **ko-KR**: Korean
- **de-DE**: German
- **fr-FR**: French
- **es-ES**: Spanish
- **it-IT**: Italian
- **ru-RU**: Russian
- **pt-BR**: Portuguese (Brazil)
- **ar-SA**: Arabic

## Common Operations

### Adding New Resources

```bash
# Add a string resource using standard path format
resw add en-US LoginButton.Text "Sign In"
resw add zh-CN LoginButton.Text "登录"

# Add with comment
resw add en-US WelcomeMessage.Text "Welcome" --comment "Displayed on home page"

# List all resources
resw list en-US Resources.resw

# Get a resource value
resw get en-US LoginButton.Text

# Check if resource exists
resw exists en-US LoginButton.Text

# Update a resource
resw update en-US LoginButton.Text "Sign In Now"

# Remove a resource
resw remove en-US OldButton.Text
```

### Cross-Language Resource Query

```bash
# Query a single resource key across all supported languages
resw query LoginButton.Text

# Query specific languages only
resw query LoginButton.Text --locales en-US,zh-CN,ja-JP

# Get detailed resource information with completeness metrics
resw query LoginButton.Text --info

# Output results in JSON format
resw query LoginButton.Text --json

# List all resources and their language availability
resw query --list-resources

# Show supported locales
resw query --locale-list
```

### Language Conversion

```bash
# Convert resources between languages using standard path format
resw convert en-US zh-CN --filename Resources.resw

# Convert with custom translations
resw convert en-US zh-CN --add-conversion "Sign In" "登录"

# Merge with existing translations
resw convert en-US zh-CN --merge --strategy keep_target

# Create backup during conversion
resw convert en-US zh-CN --backup
```

### Validation

```bash
# Check for missing translations
resw check en-US zh-CN --verbose

# Check with JSON output
resw check en-US zh-CN --json

# Save report to file
resw check en-US zh-CN --output report.txt --verbose
```

## Reference Files

For detailed information about specific operations, see:

- [Resource File Operations](references/resource-operations.md) - Detailed guide for .resw file management
- [Language Support](references/language-support.md) - Complete list of supported languages and locale codes
- [API Reference](references/api-reference.md) - All available scripts and their parameters
- [Best Practices](references/best-practices.md) - Localization development guidelines
- [Troubleshooting](references/troubleshooting.md) - Common issues and solutions