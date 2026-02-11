# WinUI3 Resource File Operations

## .resw File Structure

WinUI3 uses XML-based .resw files with the following structure:

```xml
<?xml version="1.0" encoding="utf-8"?>
<root>
  <data name="LoginButton.Text" xml:space="preserve">
    <value>Sign In</value>
  </data>
  <data name="WelcomeMessage.Text" xml:space="preserve">
    <value>Welcome to the application</value>
    <comment>Translation note: Keep it friendly and welcoming</comment>
  </data>
</root>
```

## Creating Resource Files

### Basic Resource File

Use `create` command to create a basic resource file:

```bash
resw create en-US Resources.resw
```

### Resource File with Common Resources

```bash
resw create en-US Resources.resw --basic
```

This creates a file with common app resources like:
- AppTitle.Text
- WelcomeMessage.Text
- LoginButton.Text
- SettingsButton.Text
- LoadingText.Text
- ErrorTitle.Text
- OKButton.Text
- CancelButton.Text

## Managing Resources

### Adding Resources

Add single resources:
```bash
resw add en-US LoginButton.Text "Sign In"
```

Add resources with comments:
```bash
resw add en-US "UserAccount.Name" "User Name" --comment "Display name for user profile"
```

### Updating Resources

Update existing resources:
```bash
resw update en-US LoginButton.Text "Sign In Now"
```

### Removing Resources

Remove resources:
```bash
resw remove en-US OldButton.Text
```

### Listing Resources

List all resources in a file:
```bash
resw list en-US Resources.resw
```

### Getting Resource Value

Get a specific resource value:
```bash
resw get en-US LoginButton.Text
```

### Checking Resource Existence

Check if a resource exists:
```bash
resw exists en-US LoginButton.Text
```

## Resource Naming Conventions

### Resource Naming Best Practices

1. **Use PascalCase** for resource names
2. **Include context** in the resource name
3. **Use descriptive names** that clearly indicate the purpose

### Good Resource Names
```xml
<data name="LoginButton.Text" xml:space="preserve">
  <value>Sign In</value>
</data>

<data name="SettingsPage.Title" xml:space="preserve">
  <value>Settings</value>
</data>

<data name="UserProfile.DisplayName" xml:space="preserve">
  <value>Display Name</value>
</data>

<data name="ErrorMessage.NetworkFailed" xml:space="preserve">
  <value>Network connection failed</value>
</data>
```

### Avoid Resource Names
```xml
<!-- Bad - Too generic -->
<data name="Button1" xml:space="preserve">
  <value>OK</value>
</data>

<!-- Bad - Inconsistent naming -->
<data name="login_btn_text" xml:space="preserve">
  <value>Sign In</value>
</data>

<!-- Bad - No context -->
<data name="Text" xml:space="preserve">
  <value>Welcome</value>
</data>
```

## Resource Organization

### By Page/Feature
```
Resources.resw
├── LoginPage/
│   ├── Title.Text
│   ├── UsernamePlaceholder.Text
│   ├── PasswordPlaceholder.Text
│   └── LoginButton.Text
├── SettingsPage/
│   ├── Title.Text
│   ├── AccountSection.Title
│   └── PrivacyButton.Text
└── Common/
    ├── LoadingText.Text
    ├── ErrorTitle.Text
    └── OKButton.Text
```

### By Control Type
```
Resources.resw
├── Buttons/
│   ├── Login.Text
│   ├── Save.Text
│   └── Cancel.Text
├── Titles/
│   ├── PageTitle.Text
│   └── SectionTitle.Text
└── Messages/
    ├── Welcome.Text
    ├── Error.Text
    └── Success.Text
```

## Resource File Management

### Backup Strategy
1. **Regular backups** before major changes
2. **Version control** for resource files
3. **Environment separation** for development/staging/production

### Validation Checks
- XML syntax validation
- Resource name uniqueness
- Value completeness
- Reference integrity

### File Structure Best Practices
- Keep .resw files in appropriate localization folders
- Use consistent naming across languages
- Maintain file synchronization between languages