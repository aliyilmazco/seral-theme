# Changelog

All notable changes to the Seral Theme will be documented in this file.

## [0.1.5] - 2026-12-24

- Fixed the selected and hovered rows in the light theme's side bar and panel, which had the same color as the background
- Made the selected suggestion easier to see in the light theme
- Fixed plain text between JSX and TSX tags being colored as a tag
- Fixed CSS units and color names not using the CSS value color
- Added the type color to Swift's built-in types
- Fixed plain variables inside interpolated strings being colored as text in Ruby, Swift and other languages
- Matched Python decorators to the TypeScript decorator color
- Fixed Java and Groovy package and import paths being colored as keywords
- Added links to the README translations and renewed the preview images

## [0.1.4] - 2026-12-24

The 0.1.3 package on the Marketplace was built from the 0.1.2 theme files by mistake, so its changes never reached users. This release delivers them, together with the following:

- Fixed variables inside Python function calls being colored as functions
- Fixed `null`, `undefined`, `None`, `nil` and Python's `True` and `False` showing as plain text
- Added the type color to Python built-in types and exceptions
- Added colors for added, removed and changed lines in diff files
- Fixed the YAML anchor color
- Raised the contrast of imports, Markdown headings and links, ignored files, input placeholders and the active line number
- Added 85 workbench colors that used to fall back to the VS Code defaults (tab strip, focus border, menus, command palette, status bar states, inputs, links, hover, debug toolbar)
- Matched the dark minimap background to the editor
- Limited the package to the theme files, icon, license and docs
- Rewrote the README with a corrected palette and installation steps, and renewed the preview images

## [0.1.3] - 2026-04-06

- Added 64+ missing workbench colors (diagnostics, git decoration, diff editor, scrollbar, bracket match, merge conflicts, minimap, breadcrumb, peek view)
- Added token scopes for CSS, TypeScript, YAML, Shell/Bash and variable.language (this/self/super)
- Fixed missing JSON Array Index rule in light theme
- Fixed README structure (Installation section, duplicate headings)
- Fixed package.json scripts for proper vsce usage
- Added galleryBanner for marketplace presentation
- Added separate CHANGELOG.md
- Cleaned up .vscodeignore and removed empty icon.svg
- Removed emojis from README for cleaner documentation

## [0.1.2] - 2025-09-02

- Added preview images for dark and light themes to README
- Updated JSON syntax highlighting: property names and array indexes now gold in dark theme
- Improved function color to gold in dark theme
- Various palette and scope tweaks for GitHub × Stripe consistency
- Added markdown syntax colors

## [0.1.1]

- Initial release: GitHub × Stripe inspired dark and light themes
- Comprehensive syntax highlighting for popular languages
- Extension icon and documentation
