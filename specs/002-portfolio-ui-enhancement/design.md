# Portfolio UI enhancement design

Update the shared template, bilingual model and renderer. Use a sticky header with a compact mobile link grid. Reserve header height in the root scroll container with CSS fallback offsets and browser measurements. Disable smooth scrolling for reduced motion.

Keep the wordmark as the back-to-top link. Its avatar is decorative and also supplies the local favicon. Show visible platform names with decorative external-link indicators.

Use shared semantic colors with Dark overrides. Read a stored theme in a local head script before the stylesheet. Localize the action on the toggle. If storage is blocked, allow switching for the current page. Preserve navigation and the unfiltered archive without scripts.

Verify both locales and themes at 320, 375, 768 and 1440 pixels.
