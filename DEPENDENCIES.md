# Dependencies and tested environment

| Dependency | Tested version | Purpose |
|---|---|---|
| Python | 3.12.16 | CLI, XML, JSON, subprocess and tests |
| Pillow | 13.0.0 | Font measurement, PNG verification |
| jsonschema | 4.26.0 | Draft 2020-12 schema and date/URI checks |
| Inkscape CLI | 1.4 (e7c3feb100, 2024-10-09) | Actual SVG text bounding boxes and PNG rendering |
| Liberation Sans Regular and Bold | fontversion 137625 (approximately 2.1) | Approved typeface; install both styles |
| fontconfig | System installation in tested Linux environment | Font discovery with fc-match; optional with explicit font paths |

Python dependencies are pinned in requirements.txt. The renderer uses the standard library for other operations. No model, API key, remote network service or image-generation service is required at render time once dependencies are installed.

## Linux

Install Inkscape, Liberation Sans fonts, fontconfig and Python using your package manager. For Debian/Ubuntu, a typical command is `sudo apt install inkscape fonts-liberation fontconfig python3-venv`. Package versions vary by distribution. Create a virtual environment then install requirements.txt. Check `inkscape --version` and `fc-match 'Liberation Sans:style=Bold'`. Install both fonts and ensure Inkscape can see them.

## macOS and Windows

Install Inkscape from its official distribution and Liberation Sans Regular/Bold from a trusted font distribution. Install the fonts system-wide or for the current user so Inkscape uses them. Use `--inkscape PATH` if the binary is not on PATH. Pass `--font-bold PATH --font-regular PATH` when fontconfig is absent. Those arguments select the measurement fonts; they do not install them for Inkscape. The font must also be installed where Inkscape resolves it.

Use the pinned Python dependencies with Python 3.11 or later (Pillow 13.0.0 requires at least 3.11); 3.12 is the tested version. The package was tested in Linux only. The macOS/Windows setup, fresh installation from a package index, and other renderer/font versions were not exercised. Antialiasing can differ between platforms even when layout and content are equal.

## ChatGPT execution environment

Use a code-enabled environment with an actual shell, Python, Pillow, jsonschema, Inkscape and the approved fonts. The execution environment used to create this package had all the required dependencies and rendered both resolutions. Other ChatGPT sessions may not provide Inkscape/fontconfig, OS package installation, a compiler, or network access to install missing packages. A chat-only assistant cannot execute this script. Run the evidence workflow and approval in ChatGPT, then run the approved JSON through the local CLI if the render environment is unavailable.

Inkscape emitted nonfatal GTK/Pango initialization warnings in the tested environment. Export exit codes, dimensions, SVG geometry and rendered images were checked separately. Do not treat warnings as a blanket pass; investigate any missing/incorrect output.
