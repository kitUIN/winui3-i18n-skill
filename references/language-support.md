# WinUI3 Language Support

## Supported Locales

The skill supports standard .NET locale codes with corresponding WinUI3 resource folder structures:

### Primary Languages

| Locale | Language | Region | Resource Folder | Description |
|--------|----------|---------|----------------|-------------|
| en-US | English | United States | en-US | Default language, fallback language |
| zh-CN | Chinese | Simplified | zh-CN | Simplified Chinese |
| zh-TW | Chinese | Traditional | zh-TW | Traditional Chinese |
| ja-JP | Japanese | Japan | ja-JP | Japanese |
| ko-KR | Korean | South Korea | ko-KR | Korean |
| de-DE | German | Germany | de-DE | German (Germany) |
| fr-FR | French | France | fr-FR | French (France) |
| es-ES | Spanish | Spain | es-ES | Spanish (Spain) |
| it-IT | Italian | Italy | it-IT | Italian (Italy) |
| ru-RU | Russian | Russia | ru-RU | Russian |
| pt-BR | Portuguese | Brazil | pt-BR | Portuguese (Brazil) |
| ar-SA | Arabic | Saudi Arabia | ar-SA | Arabic (Saudi Arabia) |

### Regional Variants

| Locale | Language | Region | Description |
|--------|----------|---------|-------------|
| en-GB | English | United Kingdom | British English |
| en-AU | English | Australia | Australian English |
| en-CA | English | Canada | Canadian English |
| es-MX | Spanish | Mexico | Mexican Spanish |
| fr-CA | French | Canada | Canadian French |
| de-AT | German | Austria | Austrian German |
| de-CH | German | Switzerland | Swiss German |
| pt-PT | Portuguese | Portugal | Portuguese (Portugal) |

## Resource File Organization

### Standard Structure
```
YourApp/
├── Strings/
│   ├── en-US/
│   │   └── Resources.resw
│   ├── zh-CN/
│   │   └── Resources.resw
│   ├── ja-JP/
│   │   └── Resources.resw
│   └── ... (other languages)
│
├── Pages/
│   ├── en-US/
│   │   ├── LoginPage.resw
│   │   └── SettingsPage.resw
│   ├── zh-CN/
│   │   ├── LoginPage.resw
│   │   └── SettingsPage.resw
│   └── ... (other languages)
│
└── Controls/
    ├── en-US/
    │   └── CommonControls.resw
    ├── zh-CN/
    │   └── CommonControls.resw
    └── ... (other languages)
```

### Language Fallback Order
1. **Exact match**: First tries user's exact locale (e.g., en-GB)
2. **Parent match**: Falls back to parent locale (e.g., en-US from en-GB)
3. **Default language**: Falls back to en-US if no match

## Locale-Specific Considerations

### Right-to-Left (RTL) Languages
For RTL languages like Arabic and Hebrew:

```xml
<!-- Arabic resource example -->
<data name="Navigation.Back" xml:space="preserve">
  <value>رجوع</value>
</data>

<data name="Settings.Save" xml:space="preserve">
  <value>حفظ</value>
</data>
```

** considerations:**
- UI layout needs RTL support in WinUI3
- Text alignment should be right-aligned
- Reading order considerations

### Asian Languages
**Chinese (Simplified vs Traditional):**
```xml
<!-- zh-CN (Simplified) -->
<data name="Welcome.Message" xml:space="preserve">
  <value>欢迎使用应用程序</value>
</data>

<!-- zh-TW (Traditional) -->
<data name="Welcome.Message" xml:space="preserve">
  <value>歡迎使用應用程式</value>
</data>
```

**Japanese:**
```xml
<data name="Hello.Message" xml:space="preserve">
  <value>こんにちは</value>
</data>
```

### European Languages
**German:**
```xml
<data name="LoginButton.Text" xml:space="preserve">
  <value>Anmelden</value>
</data>
```

**French:**
```xml
<data name="LoginButton.Text" xml:space="preserve">
  <value>Se connecter</value>
</data>
```

## Language Detection and Selection

### Automatic Language Detection
The skill can help with language detection by:
1. Analyzing system locale settings
2. Detecting user preferences
3. Checking regional settings

### Language Selection Strategy
1. **User preference**: Allow users to select their preferred language
2. **System locale**: Use system locale as default
3. **Fallback mechanism**: Provide fallback to English for missing translations

## Translation Quality Guidelines

### General Guidelines
1. **Context matters**: Same English term may have different translations based on context
2. **Cultural adaptation**: Consider cultural nuances and sensitivities
3. **Technical terms**: Use consistent terminology for technical concepts

### Common Translation Patterns

**UI Elements:**
- Button: "Button", "Submit", "OK", "Cancel"
- Navigation: "Back", "Next", "Previous", "Home"
- Status: "Loading", "Error", "Success", "Warning"

**Messages:**
- Error messages: Should be clear and actionable
- Success messages: Should be encouraging
- Status messages: Should be informative

## Testing and Validation

### Language-Specific Testing
1. **Character encoding**: Ensure proper UTF-8 encoding
2. **Text length**: Some languages may require more or less space
3. **Layout considerations**: Test with actual UI components
4. **RTL support**: Test for right-to-left languages

### Automated Validation
- Check for missing translations
- Validate XML syntax
- Verify resource name consistency
- Check for duplicate entries

## Performance Considerations

### Resource File Size
- Balance between many small files and few large files
- Consider loading times for different languages
- Optimize for memory usage

### Loading Strategy
- Lazy loading for resource files
- Cache frequently used translations
- Consider preloading for current language

## Migration from Other Formats

### From .resx to .resw
```bash
# Convert .resx to .resw
python scripts/convert_resx.py resources.en-US.resx Resources.en-US.resw
```

### From Excel/CSV
```bash
# Convert from CSV
python scripts/import_from_csv.py translations.csv en-US Resources.en-US.resw
```