# Dark Mode Interactive Notification Alert Badge

## 1. What does this do?
A dark-mode notification alert badge showcase where native checkboxes transition badges between glowing alert states (critical sonar pulse, warning, info) and acknowledged emerald states without JavaScript.

## 2. How is it used?
Pair a `.dab-check` checkbox with a `.dab-badge-btn` label inside `.dab-row`:

```html
<div class="dab-row">
  <input id="dab-ack-1" class="dab-check" type="checkbox" />
  <label class="dab-badge-btn dab-badge-critical" for="dab-ack-1">
    <span class="dab-count">4</span>
    <span class="dab-label-active">Critical Alerts</span>
    <span class="dab-label-done">Acknowledged</span>
  </label>
</div>
```

## 3. Why is it useful?
It combines EaseMotion CSS motion tokens (`--ease-speed-fast`, `--ease-ease-bounce`) with accessible dark-mode contrast, keyboard focus outlines, responsive layout, and `@media (prefers-reduced-motion: reduce)` fallbacks.
