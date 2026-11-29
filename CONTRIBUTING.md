# Contributing to kOS-Design

## Before changing the design system

- Check the four official themes in README.md.
- Prefer semantic tokens over platform-specific literal values.
- Explain how a change affects Desktop, PhoneOS, WatchOS, and ConsoleOS.
- Include accessibility considerations for color, motion, contrast, and text scaling.
- Do not add artwork or fonts without confirming their license and attribution requirements.

## Pull requests

A design-system pull request should include:

1. The problem and intended user experience.
2. Affected themes and platforms.
3. Token changes, including compatibility implications.
4. Accessibility impact.
5. Screenshots or implementation examples when available.
6. Asset sources and license details for any new visual material.

## Token compatibility

- Avoid renaming or removing tokens without a deprecation plan.
- Prefer additive changes.
- Document token units and semantic meaning.
- Do not encode platform-specific behavior in shared token names.
- Keep machine-readable token files valid JSON.

## Visual review

A token change is not considered final solely because it builds. Review it against existing kOS branding and representative layouts on all target form factors.

## Licensing

By contributing, you agree that software and token/tooling contributions are provided under Apache-2.0, unless a contribution is explicitly marked with another compatible license. Original documentation or artwork may be accepted under CC BY 4.0 only when its author has the right to grant that license. Never submit assets with unclear provenance.
