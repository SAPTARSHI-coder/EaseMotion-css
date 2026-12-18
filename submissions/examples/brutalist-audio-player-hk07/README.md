# Brutalist Interactive Audio Player Widget

## 1. What does this do?
A zero-JavaScript neo-brutalist audio player card with hard offset shadows, tactile press states, a CSS-only Play/Pause toggle driving animated equalizer bars, and a 3-track radio selector.

## 2. How is it used?
Wrap the display, progress meter, checkbox controls (`.bap-btn`), and track radio inputs (`.bap-track-pill`) inside `.bap-widget`:

```html
<section class="bap-widget">
  <input id="bap-play" class="bap-check" type="checkbox" checked />
  <label class="bap-btn bap-btn-play" for="bap-play">PLAY / PAUSE</label>
</section>
```

## 3. Why is it useful?
It pairs EaseMotion CSS speed tokens (`--ease-speed-fast`, `--ease-ease`) with bold brutalist contrast, keyboard focus outlines, responsive layout, and `@media (prefers-reduced-motion: reduce)` fallbacks without JavaScript.
