# kOS Design Principles

**Status:** Draft, pre-alpha  
**Date:** 2026-11-29

## Brand continuity

kOS Everywhere is one ecosystem across multiple device classes. Each product may adapt layout and interaction to its platform, but should retain recognizable kOS typography, color character, icon language, spacing rhythm, and theme identity.

The existing kOS Desktop and website are the visual references. Changes should extend that identity rather than replace it.

## Four official themes

### Dark

The baseline dark-first appearance. The existing website palette provides the initial reference:

- Background: `#040507`
- Surface: `#090C11`
- Border: `#161C26`
- Foreground: `#CDD6E1`
- Muted text: `#76839A`
- Light blue: `#86C8FF`
- Blue: `#2C62CF`
- Navy: `#16306E`

These are reference values observed in the existing website and should be checked against the current repository before becoming immutable design tokens.

### Light

A light surface system with dark readable text, clear borders, and the same kOS accent identity. The exact palette remains provisional pending comparison with existing desktop assets and contrast testing.

### Lamplight

A warm appearance with amber-influenced accents and carefully controlled warm surfaces. It should remain readable and not turn all surfaces into saturated orange or yellow.

### Liquid Glass

A translucent, layered appearance using blur and depth as progressive enhancements. Critical content must remain readable over every background. Provide an opaque fallback for unsupported hardware, reduced transparency settings, and accessibility needs.

## Accent colors

The existing kOS project identifies these accent families:

- Amber
- Slate
- Blue
- Green
- Purple
- Red

Accents should be semantic and consistent. An accent is not a substitute for success, warning, error, or disabled-state semantics.

## Typography

Use the existing kOS typography direction as the reference. The website currently uses Sora and Geist. Platform implementations may use appropriate local or system fallbacks when fonts are unavailable or redistribution rights are not established.

Text hierarchy should distinguish display, title, body, label, and supporting text. Do not rely on font weight alone to communicate hierarchy.

## Shape, spacing, and depth

Use a consistent spacing scale and restrained corner radii. Components should feel related across platforms while respecting native platform conventions. Elevation and shadows should communicate hierarchy, not decoration.

## Motion

Motion should be purposeful, brief, and interruptible. Respect reduced-motion preferences. Avoid parallax or large transitions for essential navigation.

## Accessibility

- Meet WCAG 2.2 AA contrast targets where applicable to web content.
- Support text scaling and platform accessibility font sizes.
- Ensure keyboard, switch, controller, touch, and screen-reader navigation appropriate to each platform.
- Never convey status by color alone.
- Keep focus indicators visible.
- Provide reduced-motion and reduced-transparency behavior.
- Test themes with real content, not only color swatches.

## Platform adaptation

Desktop, phone, watch, and console interfaces should use their native interaction patterns. Shared design tokens are a foundation, not a mandate to use identical layouts or controls everywhere.
