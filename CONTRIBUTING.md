# Contributing to AppProfileSafe Templates

Thank you for considering a contribution! Community templates help everyone migrate and back up application profiles more reliably.

## How to Contribute

### Adding a New Template

1. **Fork** this repository and create a branch.
2. **Create your template** as an XML file following the structure described in the [README](README.md#template-structure).
3. **Place it** in the `community/` folder with a descriptive filename: `ApplicationName-Scope.xml` (e.g., `Slack-User.xml`, `TotalCommander-User.xml`).
4. **Include the comment header** with all required fields:

```xml
<!--
  AppProfileSafe Template: Application Name (Scope)
  Scope:       User-level or Machine-level
  Context:     Run as logged-in user / SYSTEM / elevated Administrator
  Versions:    Supported application versions
  Category:    Community
  Notes:       Any known limitations or version-specific behavior
-->
```

5. **Validate** your template locally:

```bash
pip install lxml
python validate.py
```

6. **Submit a pull request** with a brief description of what the template covers and how you tested it.

### Improving an Existing Template

- Found a missing registry key or file path? Open a PR with the fix.
- Application updated and changed its storage locations? Open an issue or PR.
- Add a comment explaining what changed and which application version is affected.

## Template Guidelines

### Naming Convention

| Pattern | Example | When to use |
|---------|---------|-------------|
| `AppName-User.xml` | `Firefox-User.xml` | User-level template, no version branching needed |
| `AppName-Machine.xml` | `Firefox-Machine.xml` | Machine-level template |
| `AppName.vN-User.xml` | `Outlook.v16-User.xml` | Version-specific user template |
| `AppName.vN-Machine.xml` | `Office.v16-Machine.xml` | Version-specific machine template |

### Element Ordering (XSD requirement)

The schema enforces a strict element order. Your template will fail validation if you don't follow this:

- Inside `<Registry>`: **all `<RegKey>` first**, then **all `<RegValue>`**
- Inside `<Files>`: **all `<Folder>` first**, then **all `<File>`**

### What to Include

- **Registry keys** that store user preferences, application configuration, and connection settings.
- **Configuration files** that contain settings the user would want to preserve across machines.
- **Preference files** like custom templates, dictionaries, shortcuts, themes.

### What NOT to Include

- **Cache directories** — they regenerate automatically and can be very large.
- **Log files** — not useful for migration/restore.
- **Database files** (PST, OST, SQLite databases) — too large, often machine-specific or locked.
- **Temporary files** or session-specific state.
- **License files** — these are typically machine-bound or user-bound and not transferable.
- **Credentials or tokens** — security risk if stored in a shared backup location.

### Execution Context

Be explicit about which context your template requires:

| If your template targets... | The context is... | The suffix is... |
|---|---|---|
| HKCU, %APPDATA%, %LOCALAPPDATA%, %USERPROFILE% | User (no elevation) | `-User` |
| HKLM, %ProgramData%, %ProgramFiles% | SYSTEM or Admin | `-Machine` |

If an application stores settings in both HKCU and HKLM, create **two separate templates** (one `-User`, one `-Machine`). Do not mix HKCU and HKLM in a single template.

### Testing

Before submitting, please verify on a real Windows system:

1. The registry keys exist when the application is installed.
2. The file paths exist and contain meaningful configuration data.
3. An export → import cycle with your template produces a working application state.
4. The template works with the application version(s) listed in the comment header.

## Code of Conduct

- Be respectful in issues and pull requests.
- Provide constructive feedback on other contributions.
- If you're unsure whether a registry key or path is correct, say so — it's better to flag uncertainty than to submit wrong data silently.

## Questions?

Open an [issue](../../issues) if you need help or have questions about the template format.
