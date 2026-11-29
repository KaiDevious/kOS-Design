# kOS-Design

The shared visual language and design assets for **kOS Everywhere**.

This repository defines design tokens, theme behavior, typography, spacing, icon guidance, accessibility requirements, and asset licensing rules. Each platform implements these foundations using its native UI toolkit.

## Official themes

The official theme set contains exactly four themes:

1. **Dark** — the existing dark-first kOS visual direction.
2. **Light** — a clear, high-contrast light appearance.
3. **Lamplight** — a warm, amber-influenced appearance.
4. **Liquid Glass** — a translucent, layered appearance with restrained blur and depth.

Do not introduce additional official theme names or silently rename these themes. Platform-specific effects may be adapted to hardware and accessibility settings without changing the theme identity.

## Repository map

- `tokens/` — platform-neutral design tokens and theme definitions.
- `docs/` — design principles, accessibility, and implementation guidance.
- `assets/` — original shared artwork and visual assets, when added.
- `examples/` — illustrative usage examples.

## Design principles

- Preserve the established kOS identity rather than creating unrelated platform brands.
- Keep layouts, typography, spacing, and interaction patterns coherent across platforms.
- Use native platform controls and accessibility APIs.
- Treat motion, blur, transparency, and animation as progressive enhancements.
- Respect reduced-motion, high-contrast, text scaling, and transparency preferences.
- Never rely on color alone to communicate state.
- Keep theme names and token meanings stable across platforms.

## Theme implementation

Theme tokens are semantic. Platform clients should map them to native colors, typography, elevation, materials, and controls. Do not hardcode one platform's rendering assumptions into the shared token contract.

The token definitions are an initial draft. Values marked provisional require visual review against the existing kOS website, desktop UI, and approved brand assets before a stable release.

## Related repositories

- [kOS Desktop](https://github.com/KaiDevious/kOS)
- [kOS-PhoneOS](https://github.com/KaiDevious/kOS-PhoneOS)
- [kOS-WatchOS](https://github.com/KaiDevious/kOS-WatchOS)
- [kOS-ConsoleOS](https://github.com/KaiDevious/kOS-ConsoleOS)
- [kOS-Core](https://github.com/KaiDevious/kOS-Core)
- [kOS-Connect](https://github.com/KaiDevious/kOS-Connect)
- [kOS-Cloud](https://github.com/KaiDevious/kOS-Cloud)

## Licensing

Software, token definitions, and tooling are covered by the repository's Apache-2.0 LICENSE unless a file states otherwise. Original documentation and artwork added under `docs/` or `assets/` may be separately licensed under Creative Commons Attribution 4.0 International (CC BY 4.0), with an explicit notice. Third-party assets retain their original licenses and attribution.
