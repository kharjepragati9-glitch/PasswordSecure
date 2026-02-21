# Secure Vault Browser Extension

A Chrome/Edge browser extension for auto-filling passwords from your Secure Vault.

## Features

- 🔐 Auto-detect password fields on websites
- 🚀 Quick access to passwords for current site
- 🔄 Real-time sync with your Secure Vault
- 🎨 Beautiful, modern UI
- 🔒 Secure communication with local vault

## Installation

### Chrome/Edge

1. Open Chrome/Edge and navigate to `chrome://extensions/` (or `edge://extensions/`)
2. Enable "Developer mode" (toggle in top right)
3. Click "Load unpacked"
4. Select the `browser_extension` folder
5. The extension icon will appear in your toolbar

### Firefox

1. Open Firefox and navigate to `about:debugging#/runtime/this-firefox`
2. Click "Load Temporary Add-on"
3. Select the `manifest.json` file from the `browser_extension` folder

## Usage

1. **Start your Secure Vault server**
   ```bash
   python manage.py runserver 8080
   ```

2. **Log in to Secure Vault** at http://127.0.0.1:8080

3. **Click the extension icon** when visiting a website

4. **Select a password** from the list to auto-fill

## How It Works

1. The extension detects when you're on a login page
2. It queries your local Secure Vault for matching passwords
3. Click a password entry to auto-fill the form
4. All communication happens locally - no data leaves your computer

## Security Notes

- ✅ Extension only works with local vault (127.0.0.1:8080)
- ✅ Requires active login session
- ✅ Master password verification required for decryption
- ✅ No data sent to external servers
- ✅ All passwords remain encrypted

## Limitations

- Currently works only with local vault instance
- Requires Secure Vault to be running
- Master password verification needed for each session

## Future Enhancements

- [ ] Automatic form detection and filling
- [ ] Password generation from extension
- [ ] Multiple vault support
- [ ] Keyboard shortcuts
- [ ] Context menu integration
- [ ] Password strength indicator

## Troubleshooting

**Extension shows "Cannot connect"**
- Make sure Secure Vault is running on port 8080
- Check that you're logged in to the vault

**No passwords shown**
- Verify you have passwords saved for the current website
- Try refreshing the extension

**Auto-fill not working**
- Some websites block auto-fill for security
- Try copying the password manually instead

## Development

To modify the extension:

1. Edit files in `browser_extension/` folder
2. Go to `chrome://extensions/`
3. Click the refresh icon on the Secure Vault extension
4. Test your changes

## Files

- `manifest.json` - Extension configuration
- `popup.html` - Extension popup UI
- `popup.js` - Popup logic
- `content.js` - Page interaction script
- `background.js` - Background service worker
- `icons/` - Extension icons (create these)

## Creating Icons

You need to create three icon sizes:
- 16x16 pixels (toolbar)
- 48x48 pixels (extension management)
- 128x128 pixels (Chrome Web Store)

Save them as PNG files in the `icons/` folder.

## License

Same as Secure Vault main project.
