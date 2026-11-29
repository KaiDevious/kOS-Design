# Accessibility Requirements

Accessibility is a baseline requirement for every kOS theme and platform.

## Color and contrast

- Text and interactive controls must remain legible in all four themes.
- For web interfaces, target WCAG 2.2 AA contrast requirements: 4.5:1 for normal text and 3:1 for large text and applicable UI components.
- Do not communicate success, error, warning, selection, or connectivity using color alone.
- Provide clear focus, pressed, selected, disabled, and error states.

## Motion and effects

- Respect operating-system reduced-motion settings.
- Avoid flashing, rapid pulsing, and unnecessary parallax.
- Provide a reduced-transparency or opaque rendering path for Liquid Glass.
- Do not animate essential information in a way that cannot be paused or understood.

## Input and assistive technology

Each platform must support its relevant native accessibility APIs, screen readers, keyboard or controller navigation, switch access, and text scaling.

## Validation

Review all themes with:
- Contrast analysis.
- Large text and text scaling.
- Keyboard/controller focus traversal.
- Screen-reader labels and reading order.
- Reduced motion and reduced transparency enabled.
- Color-vision simulation as a supplementary check, not a substitute for semantic design.
