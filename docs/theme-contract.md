# Theme Contract

**Status:** Draft, pre-alpha

## Canonical theme identifiers

The only official theme identifiers are:

- `dark`
- `light`
- `lamplight`
- `liquid-glass`

Display names are Dark, Light, Lamplight, and Liquid Glass respectively.

Clients MUST preserve these identifiers when exchanging theme preferences. A platform that cannot render a theme's full effects MUST provide a faithful accessible fallback rather than inventing a fifth theme.

## Required semantic token groups

Every platform implementation should map these semantic groups:

- `color.background`
- `color.surface`
- `color.surface-elevated`
- `color.foreground`
- `color.muted`
- `color.border`
- `color.accent`
- `color.focus`
- `color.success`
- `color.warning`
- `color.danger`
- `typography.display`
- `typography.title`
- `typography.body`
- `typography.label`
- `shape.radius-small`
- `shape.radius-medium`
- `shape.radius-large`
- `spacing.*`
- `motion.duration-short`
- `motion.duration-standard`
- `motion.duration-long`

## Theme preference synchronization

A theme preference may be synchronized through kOS-Core only when the user enables appearance sync. The preference should contain the canonical theme identifier and optional accent identifier, not a dump of platform-specific system configuration.

If a receiving platform does not support a requested effect, it should preserve the theme identity and map to its accessible native equivalent.

## Liquid Glass fallback

Blur, translucency, and material effects are optional rendering capabilities. The theme MUST remain legible with opaque surfaces, reduced transparency, and reduced motion. Do not make text contrast depend on the content behind a translucent surface.
