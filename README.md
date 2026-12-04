# SnowTech Labs

**Technology without boundaries.**

SnowTech Labs is an independent technology lab focused on researching, designing, building, and maintaining useful digital products.

We explore software engineering, artificial intelligence, applications, games, cloud infrastructure, security, and emerging technologies. We choose tools based on the problem—not the other way around.

## Website

The institutional website is a lightweight static site built with HTML, CSS, and vanilla JavaScript.

- Entry point: `index.html`
- Styles: `styles.css`
- Interactions: `script.js`
- Brand mark: `assets/snowflake.svg`
- Primary logo lockup: `assets/logo-lockup.svg`
- Monochrome mark: `assets/snowflake-mono.svg`
- Favicon: `assets/favicon.svg`

See [`BRAND_ASSETS.md`](BRAND_ASSETS.md) for usage guidance. Public brand assets intentionally exclude personal photographs and private-life references.

To preview locally, open `index.html` in a browser or run a local static server from the repository root:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

The GitHub Pages workflow is prepared in `.github/workflows/pages.yml`. To publish, enable GitHub Pages in repository settings and select **GitHub Actions** as the build and deployment source. The repository is currently private; public access and plan eligibility should be checked before enabling publication.

## What we do

| Domain | Focus |
| --- | --- |
| **SnowAI** | AI-powered products, assistants, agents, and automation |
| **SnowApps** | Web, desktop, and mobile applications |
| **SnowGames** | Games, interactive experiences, and development tools |
| **SnowSystems** | Software systems, developer tools, and productivity |
| **SnowCloud** | Cloud services, infrastructure, and DevOps |
| **SnowSecurity** | Privacy, secure engineering, and defensive security |
| **SnowResearch** | Research, prototypes, and technical experiments |

These are the lab's initial domains. They are organizational concepts, not claims that separate products already exist.

## Engineering principles

- Solve real problems and validate assumptions early.
- Prioritize user value, accessibility, privacy, and security.
- Select languages and frameworks according to project requirements.
- Prefer simple, maintainable architectures over unnecessary complexity.
- Test important behavior and automate repeatable checks.
- Document decisions, trade-offs, setup, and operations.
- Be transparent about limitations, costs, and data handling.
- Release incrementally and maintain what we ship.

## Technology

There is no single required programming language. Depending on the project, the lab may use Python, TypeScript, JavaScript, Go, Rust, C, C++, C#, Java, Kotlin, Swift, Dart, PHP, Ruby, SQL, Bash, PowerShell, Lua, and other technologies.

## Repository purpose

This repository is the governance, brand, and website foundation of SnowTech Labs. Product source code should live in dedicated repositories with their own requirements, architecture, lifecycle, and release process.

## Current status

SnowTech Labs is in its foundation phase. The first institutional website and working visual identity are now in the repository. No public product release is announced yet.

## Contact and contribution

Project-specific support and contribution instructions will be published with each product. Do not submit secrets, credentials, personal data, or proprietary information in issues or pull requests.
