# Glowing Glassmorphism Video Player Control

## 1. What does this do?
A zero-JavaScript glassmorphism video player control bar featuring glowing ambient backdrops, frosted `backdrop-filter` glass styling, a glowing progress scrub bar, and native checkbox toggles for Play/Pause, Sound, and Captions.

## 2. How is it used?
Place the `.gvc-controls` glass bar inside `.gvc-viewport` using hidden checkboxes paired with `.gvc-glass-btn` labels:

```html
<div class="gvc-controls">
  <div class="gvc-progress-track">
    <div class="gvc-progress-fill"><span class="gvc-progress-thumb"></span></div>
  </div>
  <input id="gvc-play-toggle" class="gvc-hidden-check" type="checkbox" checked />
  <label class="gvc-glass-btn gvc-play-btn" for="gvc-play-toggle">
    <span class="gvc-play-glyph" aria-hidden="true"></span>
  </label>
</div>
```

## 3. Why is it useful?
It combines EaseMotion CSS design tokens (`--ease-glass-bg`, `--ease-glass-border`, `--ease-ease-bounce`, `--ease-speed-medium`) with responsive layout, keyboard focus indicators, and `@media (prefers-reduced-motion: reduce)` fallbacks.
