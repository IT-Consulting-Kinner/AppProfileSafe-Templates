# AppProfileSafe — Application Definition Templates

Ready-to-use application definitions for [AppProfileSafe](https://www.appprofilesafe.com), the Windows application profile migration and backup tool.

Each template defines which registry keys and files to export/import for a specific application. Templates are validated against the official XSD schema and include metadata about execution context, supported versions, and known limitations.

## Quick Start

1. Download the `.xml` file for your application.
2. Place it in your AppProfileSafe definitions folder.
3. Reference it by `EntryName` in your CLI commands:

```batch
AppProfileSafe.CLI.exe --export --apps "Firefox-User,Outlook.v16-User" --manifestFile "\\server\backups\Manifest.xml"
```

## Template Categories

| Folder | Contents | Templates |
|--------|----------|-----------|
| [`browsers/`](browsers/) | Firefox, Chrome, Edge | 6 |
| [`office/`](office/) | Outlook, Office (Word/Excel/PowerPoint), Teams | 7 |
| [`enterprise/`](enterprise/) | Citrix Workspace, SAP GUI, Acrobat Reader, SSMS | 7 |
| [`developer/`](developer/) | VS Code, PuTTY, WinSCP, FileZilla, Git, Notepad++, KeePass, Windows Terminal | 9 |
| [`community/`](community/) | Thunderbird, VLC, Remote Desktop, mRemoteNG, Greenshot | 6 |

## Execution Context

Every template specifies which Windows execution context it requires. This matters for [split-job architectures](https://support.appprofilesafe.com/pages/85/Split+Jobs+by+Permission+Scope) where machine-level and user-level exports run as separate scheduled tasks.

| Suffix | Context | Runs as | What it captures |
|--------|---------|---------|------------------|
| `-User` | User session | Logged-in user (no elevation needed) | HKCU registry, %APPDATA%, %LOCALAPPDATA% |
| `-Machine` | Machine level | SYSTEM or elevated Administrator | HKLM registry, %ProgramData%, %ProgramFiles% |

**Rule of thumb:** `-User` templates go into your logon-triggered export job. `-Machine` templates go into your SYSTEM-context nightly export job.

## Version Variants

Some applications use different registry paths across major versions:

| File pattern | Covers |
|---|---|
| `Outlook.v16-User.xml` | Outlook 2016, 2019, 2021, Microsoft 365 |
| `Outlook.v15-User.xml` | Outlook 2013 |
| `Office.v16-User.xml` | Office 2016, 2019, 2021, Microsoft 365 |
| `Office.v15-User.xml` | Office 2013 |
| `Teams.v2-User.xml` | New Teams (MSIX, shipped since 2023) |
| `Teams.v1-User.xml` | Classic Teams (Electron, legacy) |
| `SSMS.v20-User.xml` | SQL Server Management Studio 20 |
| `SSMS.v19-User.xml` | SQL Server Management Studio 19 |
| `SSMS.v18-User.xml` | SQL Server Management Studio 18 |

Microsoft uses registry path `16.0` for all Office versions from 2016 onward (including Microsoft 365). Only Office 2013 uses `15.0`.

## Schema Validation

All templates are validated against [`schema/AppProfileSafe_App-v1_0_0.xsd`](schema/AppProfileSafe_App-v1_0_0.xsd). The CI pipeline runs validation automatically on every push and pull request.

To validate locally:

```bash
pip install lxml
python validate.py
```

## Template Structure

Each template follows this XML structure:

```xml
<?xml version="1.0" encoding="utf-8"?>
<!--
  AppProfileSafe Template: Application Name (Scope)
  Scope:       User-level or Machine-level
  Context:     Run as logged-in user / SYSTEM / elevated Administrator
  Versions:    Supported application versions
  Category:    Category name (for community templates)
  Notes:       Known limitations, size warnings, version-specific behavior
-->
<AppDefinition xmlns="urn:appprofilesafe:app:v1"
               EntryName="Application-Scope"
               SchemaVersion="1.0.0">
  <Registry>
    <RegKey>HKCU\Software\...</RegKey>     <!-- full registry subtree -->
    <RegValue>HKCU\Software\...\Value</RegValue>  <!-- single registry value -->
  </Registry>
  <Files>
    <Folder>%APPDATA%\...</Folder>   <!-- entire folder (recursive) -->
    <File>%APPDATA%\...\config.xml</File>  <!-- single file -->
  </Files>
</AppDefinition>
```

**XSD element ordering rules:**
- Inside `<Registry>`: all `<RegKey>` elements first, then all `<RegValue>` elements.
- Inside `<Files>`: all `<Folder>` elements first, then all `<File>` elements.

## Contributing

We welcome community contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Before submitting a PR:**
1. Validate your template: `python validate.py`
2. Include the full comment header (Scope, Context, Versions, Notes)
3. Place community templates in `community/`
4. Test on a real Windows system with the target application installed

## Important Notes

- **Test before production use.** Registry paths and file locations can vary between application versions, installation methods (MSI vs. MSIX vs. portable), and enterprise configurations (GPO overrides, folder redirection).
- **PST/OST files are excluded** from Outlook templates — they are too large and machine-specific.
- **Browser caches are excluded** — they regenerate automatically and can be several GB.
- **VS Code extensions are excluded by default** — uncomment the Folder entry if needed (can be 500 MB+).
- Templates use Windows environment variables (`%APPDATA%`, `%LOCALAPPDATA%`, etc.) which AppProfileSafe resolves at runtime based on the execution context.

## License

This repository is licensed under the [MIT License](LICENSE). You are free to use, modify, and distribute these templates in any environment.

The templates are provided as-is. AppProfileSafe and its trademarks are property of [IT-Consulting Kinner](https://www.it-c-k.com).

## Links

- [AppProfileSafe Website](https://www.appprofilesafe.com)
- [Online Documentation](https://support.appprofilesafe.com)
- [Best Practice Guides](https://support.appprofilesafe.com/pages/83/Best+Practices)
- [CLI Reference](https://support.appprofilesafe.com/pages/54/CLI+Reference)
- [Download Evaluation](https://www.appprofilesafe.com/page/1769676267/422/download)
