# WinUI3 i18n Skill Troubleshooting Guide

## Common Issues and Solutions

### 1. Resource File Issues

**Issue: XML Syntax Errors**
```
Error: ParseError: not well-formed (invalid token)
```

**Solutions:**
- Check for malformed XML tags
- Ensure proper escaping of special characters
- Use XML editor for validation
- Check XML syntax by parsing the file:
  ```bash
  python -c "import xml.etree.ElementTree as ET; ET.parse('Strings/en-US/Resources.resw')"
  ```

**Issue: Missing Resource Files**
```
Error: FileNotFoundError: Resource file not found: Strings/en-US/Resources.resw
```

**Solutions:**
- Verify file path and existence
- Check correct directory structure (Strings/{locale}/Resources.resw)
- Create missing resource files:
  ```bash
  resw create en-US Resources.resw
  ```

**Issue: Character Encoding Problems**
```
Error: UnicodeDecodeError: 'utf-8' codec can't decode byte
```

**Solutions:**
- Ensure files are saved as UTF-8
- Convert encoding if necessary:
  ```bash
  iconv -f gbk -t utf-8 input.resw > output.resw
  ```

### 2. Translation Management Issues

**Issue: Missing Translations**
```
Error: Missing translations found: 15
```

**Solutions:**
- Use check command to identify issues:
  ```bash
  resw check en-US zh-CN --verbose
  ```
- Create missing translations using convert command:
  ```bash
  resw convert en-US zh-CN
  ```

**Issue: Empty Translation Values**
```
Warning: Empty translation found for "LoginButton.Text"
```

**Solutions:**
- Review empty translations
- Update with proper translated values:
  ```bash
  resw update zh-CN LoginButton.Text "登录"
  ```

**Issue: Duplicate Resource Names**
```
Error: Duplicate resource name found: "Title.Text"
```

**Solutions:**
- Search for duplicates in the .resw file
- Rename resources to be more specific:
  ```bash
  resw add en-US LoginPage.Title "Login"
  ```

### 3. Command Execution Issues

**Issue: Module Not Found**
```
Error: python: No module named 'winui3_i18n'
```

**Solutions:**
- Ensure you're in the correct directory where winui3_i18n is located
- Install the module or add it to PYTHONPATH:
  ```bash
  pip install -e .  # If setup.py exists
  # Or
  export PYTHONPATH="${PYTHONPATH}:/path/to/winui3-i18n-skill"
  ```

**Issue: Permission Denied**
```
Error: Permission denied: 'Resources.en-US.resw'
```

**Solutions:**
- Check file permissions:
  ```bash
  ls -la Resources.en-US.resw
  ```
- Modify file permissions:
  ```bash
  chmod 644 Resources.en-US.resw
  ```

**Issue: Python Module Missing**
```
Error: ModuleNotFoundError: No module named 'openpyxl'
```

**Solutions:**
- Install required dependencies:
  ```bash
  pip install openpyxl
  ```
- Or run with minimal dependencies:
  ```bash
  python scripts/basic_operations.py Resources.resw
  ```

### 4. WinUI3 Application Issues

**Issue: Resources Not Loading**
```
Error: The resource "LoginButton.Text" could not be found.
```

**Solutions:**
- Verify resource file is in correct location:
  ```bash
  ls -la Strings/en-US/Resources.resw
  ```
- Check if resource exists in file:
  ```bash
  resw get en-US LoginButton.Text
  ```
- Verify app is looking in correct folder structure

**Issue: Language Not Switching**
```
Error: Application language not changing after user selection
```

**Solutions:**
- Ensure proper language switching code:
  ```csharp
  var appLanguage = new Windows.Globalization.Language(languageCode);
  CoreApplication.GetCurrentView().Language = appLanguage;
  ```
- Force UI refresh after language change
- Check if language code is supported

**Issue: Text Layout Issues**
```
Error: Text overflow in UI components with translated text
```

**Solutions:**
- Review text lengths in resource files:
  ```bash
  resw list zh-CN --json | python -c "import json,sys; data=json.load(sys.stdin); [print(f'{d[\"name\"]}: {len(d[\"value\"])} chars') for d in data]"
  ```
- Test with different font sizes
- Adjust UI layout to accommodate longer text
- Use adaptive UI layouts

### 5. Performance Issues

**Issue: Slow Resource Loading**
```
Warning: Resource loading took 2.3 seconds
```

**Solutions:**
- Optimize resource file size by removing unused resources
- Split large resource files into smaller, feature-specific files
- Cache frequently used resources
- Use lazy loading for non-critical resources

**Issue: High Memory Usage**
```
Error: Memory usage exceeded 100MB for resource files
```

**Solutions:**
- Check file sizes and resource counts:
  ```bash
  resw list en-US --json | python -c "import json,sys; data=json.load(sys.stdin); print(f'Total resources: {len(data)}')"
  ```
- Split large resource files into smaller ones
- Use efficient data structures
- Implement resource unloading

### 6. Cross-Platform Issues

**Issue: Path Separators**
```
Error: Path not found on Windows: ./Strings/en-US/Resources.resw
```

**Solutions:**
- Use platform-agnostic path handling:
  ```python
  import os
  path = os.path.join('Strings', 'en-US', 'Resources.resw')
  ```

**Issue: File Naming Issues**
```
Error: Invalid filename on macOS: Resources.en-US.resw
```

**Solutions:**
- Use valid filenames across platforms:
  - Avoid special characters
  - Use consistent naming conventions
  - Test on all target platforms

### 7. Integration Issues

**Issue: CI/CD Pipeline Fails**
```
Error: Resource validation failed in CI pipeline
```

**Solutions:**
- Configure CI environment properly:
  ```yaml
  # GitHub Actions example
  steps:
    - name: Setup Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.8'
    - name: Check translations
      run: resw check en-US zh-CN --verbose
    - name: List all resources
      run: resw query --list-resources
  ```

**Issue: Build Tools Integration**
```
Error: MSBuild cannot find resource files
```

**Solutions:**
- Ensure proper file inclusion in project:
  ```xml
  <ItemGroup>
    <Content Include="Strings\**\*.resw" />
  </ItemGroup>
  ```
- Check build configuration
- Verify file copying settings

## Debugging Tools

### 1. Resource Validation
Use Python directly to validate XML:
```bash
python -c "import xml.etree.ElementTree as ET; ET.parse('Strings/en-US/Resources.resw')" && echo "Valid XML"
```

**Features:**
- Check XML syntax
- Validate resource file structure

### 2. Resource Inspector
List all resources in a file:
```bash
resw list en-US --json
```

**Features:**
- Display all resources with values
- JSON output for further processing
- Filter and search capabilities

### 3. Translation Quality Check
Check translation completeness:
```bash
resw check en-US zh-CN --verbose
```

**Features:**
- Check translation completeness
- Detect missing translations
- Generate detailed reports
- Identify empty values

### 4. Resource Query
Query resources across languages:
```bash
resw query --list-resources
resw query LoginButton.Text --info
```

**Features:**
- List all resources and their language availability
- Get completeness metrics
- Compare translations across languages

## Prevention Strategies

### 1. Automated Validation
Set up pre-commit hooks:
```bash
#!/bin/bash
# .git/hooks/pre-commit
resw check en-US zh-CN --verbose
resw check en-US ja-JP --verbose
```

### 2. Regular Maintenance
Schedule regular checks:
```bash
# Weekly check - create a simple script
cat > weekly_check.sh << 'EOF'
#!/bin/bash
for lang in zh-CN ja-JP fr-FR de-DE; do
    echo "Checking $lang..."
    resw check en-US $lang --verbose
done
EOF
chmod +x weekly_check.sh
```

### 3. Error Monitoring
Monitor for missing translations:
```bash
# Check all languages and log results
resw check en-US zh-CN --json > check_zh.json
resw check en-US ja-JP --json > check_ja.json
```

### 4. Backup Strategy
The convert command creates automatic backups:
```bash
# Backup is created automatically when using --backup flag
resw convert en-US zh-CN --backup
```

## Community Support

### Getting Help
1. Check this troubleshooting guide
2. Review best practices documentation
3. Search existing issues
4. Create new issue with detailed information

### Reporting Issues
When reporting issues, include:
- Error message and stack trace
- Steps to reproduce
- Environment information
- Expected vs actual behavior
- Sample resource files (if applicable)

### Contributing Solutions
1. Fork the repository
2. Create feature branch
3. Implement solution
4. Add tests
5. Submit pull request

## Quick Reference

### Emergency Fixes
**Missing translations:**
```bash
resw check en-US zh-CN --verbose
resw convert en-US zh-CN
```

**XML errors:**
```bash
python -c "import xml.etree.ElementTree as ET; ET.parse('Strings/en-US/Resources.resw')"
```

**Resource updates:**
```bash
resw add en-US NewResource.Text "Value"
resw convert en-US zh-CN --merge
```

### Performance Optimization
**Large resource files:**
```bash
# Check resource count
resw list en-US --json | python -c "import json,sys; print(len(json.load(sys.stdin)))"

# Consider splitting large files by feature
resw create en-US LoginPage.resw --basic
resw create en-US SettingsPage.resw --basic
```

**Memory usage:**
```bash
# Check file sizes and resource counts
resw query --list-resources
resw list en-US --json | python -c "import json,sys; data=json.load(sys.stdin); print(f'Total: {len(data)} resources')"
```

This troubleshooting guide should help you resolve common issues when working with the WinUI3 i18n skill. For more specific issues, please refer to the detailed documentation and community support channels.