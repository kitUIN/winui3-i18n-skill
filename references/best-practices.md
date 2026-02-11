# WinUI3 Internationalization Best Practices

## Development Workflow

### 1. Planning Phase

**Resource Management Strategy:**
- Define supported languages during project planning
- Create resource naming conventions early
- Plan resource file organization structure
- Establish translation workflow

**Resource Planning Checklist:**
- [ ] Identify target markets and languages
- [ ] Define resource naming conventions
- [ ] Plan resource file structure
- [ ] Set up translation workflow
- [ ] Create fallback strategy
- [ ] Plan for RTL support if needed

### 2. Development Phase

**Resource File Management:**
- Use consistent naming across all resource files
- Organize resources by feature/page rather than randomly
- Keep resource files in appropriate language folders
- Maintain backup of resource files before major changes

**Development Best Practices:**
- Start with English as the base language
- Create resources for all strings displayed in the UI
- Use descriptive resource names that include context
- Add comments for strings that may need special attention
- Test with actual UI components early and often

### 3. Testing Phase

**Testing Checklist:**
- [ ] Test all languages in the actual app
- [ ] Verify text fits in UI components for all languages
- [ ] Test with different font sizes and screen sizes
- [ ] Validate RTL support for right-to-left languages
- [ ] Check for missing or incomplete translations
- [ ] Test error messages and edge cases

**Testing Tools:**
- Use `resw check` to verify translation completeness
- Manually review translations for cultural appropriateness
- Test with native speakers when possible
- Automated testing for missing translations

### 4. Deployment Phase

**Deployment Considerations:**
- Package resource files with the application
- Implement language switching in the UI
- Consider loading performance for resource files
- Plan for updates and additions to translations

## Resource Management

### File Organization

**Recommended Structure:**
```
YourApp/
├── Strings/
│   ├── en-US/
│   │   ├── Resources.resw
│   │   ├── Pages/
│   │   │   ├── LoginPage.resw
│   │   │   └── SettingsPage.resw
│   │   └── Controls/
│   │       ├── CommonControls.resw
│   │       └── NavigationControls.resw
│   ├── zh-CN/
│   │   ├── Resources.resw
│   │   ├── Pages/
│   │   │   ├── LoginPage.resw
│   │   │   └── SettingsPage.resw
│   │   └── Controls/
│   │       ├── CommonControls.resw
│   │       └── NavigationControls.resw
│   └── ... (other languages)
```

**File Naming Conventions:**
- Use PascalCase for resource file names: `Resources.resw`
- Include resource context in file names: `LoginPage.resw`
- Keep consistent naming across all languages
- Avoid special characters in filenames

### Resource Naming

**Naming Guidelines:**
```
Good Examples:
- LoginPage.Title
- LoginButton.Text
- SettingsPage.SaveButton.Text
- ErrorMessage.NetworkError
- UserProfile.DisplayName

Bad Examples:
- Title (too generic)
- Login (ambiguous)
- Text1 (no context)
- button_ok (inconsistent casing)
```

**Naming Patterns by Type:**
```
Page Titles:
- LoginPage.Title
- SettingsPage.Title
- ProfilePage.Title

Button Text:
- LoginButton.Text
- SaveButton.Text
- CancelButton.Text
- DeleteButton.Text

Error Messages:
- ErrorMessage.NetworkError
- ErrorMessage.PermissionDenied
- ErrorMessage.ValidationError

Status Messages:
- Status.Loading
- Status.Success
- Status.Error
```

### Resource Content Guidelines

**Content Best Practices:**
- Keep text concise but clear
- Avoid jokes or culturally specific references
- Use consistent terminology across the app
- Provide context in comments for translators
- Test text length in actual UI components

**Content to Avoid:**
- Date/time formats (use localized formatting)
- Numbers (use localized formatting)
- Measurement units (use localized units)
- Hardcoded URLs or paths
- Technology-specific jargon

## Translation Management

### Translation Process

**Step-by-Step Workflow:**
1. **Development**: Create English resources
2. **Extraction**: Extract all translatable strings
3. **Translation**: Send to translation service/professional
4. **Review**: Review translations for accuracy
5. **Integration**: Add translated resources to app
6. **Testing**: Test with actual UI components
7. **Maintenance**: Update translations as app changes

**Translation Quality Control:**
- Have translations reviewed by native speakers
- Check for cultural appropriateness
- Verify technical terms are translated consistently
- Test translations in the actual app context

### Translation Service Integration

**Popular Translation Services:**
- Microsoft Translator
- Google Translate API
- DeepL
- Professional translation services
- Community translation platforms

**File Formats for Translation:**
- CSV for simple spreadsheets
- XLSX for complex translations with metadata
- JSON for web applications
- PO files for professional translation tools

### Resource Synchronization

**Keeping Resources in Sync:**
1. **Version control**: Use Git for resource files
2. **Regular audits**: Check for missing translations
3. **Automated validation**: Use validation scripts
4. **Change tracking**: Monitor changes in resource files
5. **Backup strategy**: Keep regular backups

**Synchronization Strategy:**
```
When English resources change:
1. Extract new/changed strings
2. Update translation files
3. Send to translation service
4. Update all language files
5. Validate all translations
6. Test in app
```

## Technical Implementation

### WinUI3-Specific Considerations

**Resource Loading:**
```csharp
// Set application language
CoreApplication.GetCurrentView().Language = new Windows.Globalization.Language("zh-CN");

// Access localized resources
var resourceLoader = ResourceLoader.GetForCurrentView();
string buttonText = resourceLoader.GetString("LoginButton.Text");
```

**Dynamic Language Switching:**
```csharp
public void ChangeLanguage(string languageCode)
{
    var appLanguage = new Windows.Globalization.Language(languageCode);
    CoreApplication.GetCurrentView().Language = appLanguage;

    // Force UI refresh
    OnPropertyChanged(null);
}
```

**Localization Files:**
- Store in `Strings/{locale}/` folders
- Include `Resources.resw` for main app resources
- Use feature-specific files for organization
- Follow Windows app packaging guidelines

### Performance Optimization

**Resource Loading Performance:**
- Load resource files on demand
- Cache frequently accessed resources
- Minimize file size for faster loading
- Use async loading for large resource files

**Memory Management:**
- Unload resource files when not needed
- Use efficient data structures for resource storage
- Monitor memory usage with large resource sets
- Implement lazy loading for resources

## Quality Assurance

### Automated Testing

**Test Scripts:**
- Use `resw check` for translation completeness
- Use `resw query --list-resources` to list all resources
- Use `resw list` to view file contents
- Implement automated tests in CI/CD pipeline

**Test Coverage:**
- XML syntax validation
- Resource name uniqueness
- Translation completeness
- File existence validation
- Character encoding validation

### Manual Testing

**Manual Testing Checklist:**
- [ ] Review all translations for accuracy
- [ ] Test UI layout with different languages
- [ ] Check text truncation and overflow
- [ ] Test with different font sizes
- [ ] Verify RTL support for right-to-left languages
- [ ] Test error and status messages
- [ ] Validate date/time formatting

**Testing Tools:**
- WinUI3 emulator for different screen sizes
- Language switching simulation
- Text measurement tools
- Visual inspection tools

## Maintenance and Updates

### Regular Maintenance

**Maintenance Tasks:**
- Regular audits of resource files
- Update translations for new features
- Remove unused resources
- Fix translation errors
- Add new languages as needed

**Maintenance Schedule:**
- Weekly: Check for missing translations
- Monthly: Review and update translations
- Quarterly: Full audit of all resources
- Annually: Review supported languages and regions

### Version Control

**Version Control Best Practices:**
- Store all resource files in Git
- Use meaningful commit messages
- Tag releases with language versions
- Keep translations in sync with code changes
- Use branches for major translations updates

**Branch Strategy:**
```
main branch: Always in sync with English resources
translation branch: For major translation updates
feature branch: For feature-specific translations
```

## Common Pitfalls and Solutions

### Resource Management Issues

**Issue**: Resources scattered across multiple locations
**Solution**: Centralize resource files in structured directories

**Issue**: Inconsistent naming conventions
**Solution**: Define and enforce naming standards

**Issue**: Missing translations
**Solution**: Implement automated checking and validation

### Technical Issues

**Issue**: XML syntax errors
**Solution**: Use validation scripts and XML editors

**Issue**: Character encoding problems
**Solution**: Use UTF-8 encoding consistently

**Issue**: Resource loading performance
**Solution**: Implement lazy loading and caching

### Translation Quality Issues

**Issue**: Poor quality translations
**Solution**: Work with professional translation services

**Issue**: Cultural insensitivity
**Solution**: Review translations with native speakers

**Issue**: Inconsistent terminology
**Solution**: Create a terminology glossary

## Template Resources

### New Project Setup Template
```
NewProject/
├── Strings/
│   ├── en-US/
│   │   └── Resources.resw (created with --basic)
│   └── zh-CN/
│       └── Resources.resw (copy from en-US, translate)
├── Pages/
│   ├── en-US/
│   │   ├── LoginPage.resw
│   │   └── SettingsPage.resw
│   └── zh-CN/
│       ├── LoginPage.resw
│       └── SettingsPage.resw
└── Controls/
    ├── en-US/
    │   └── CommonControls.resw
    └── zh-CN/
        └── CommonControls.resw
```

### Resource File Template
```xml
<?xml version="1.0" encoding="utf-8"?>
<root>
  <data name="AppTitle.Text" xml:space="preserve">
    <value>My Application</value>
    <comment>Main application title</comment>
  </data>
  <data name="WelcomeMessage.Text" xml:space="preserve">
    <value>Welcome to the application</value>
    <comment>Display when app starts</comment>
  </data>
</root>
```