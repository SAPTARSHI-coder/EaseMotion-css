# SaaS Modern Floating Notification Alert Badge

## 1. What does this do?
A zero-JavaScript SaaS notification alert badge showcase featuring floating status pills, a sonar-pulsing unread counter inside a native `<details>` popover, and smooth card elevation transitions.

## 2. How is it used?
Attach `.sfb-floating-pill` inside a relative `.sfb-card` container, or wrap `.sfb-counter-badge` inside a `<details>` trigger for an expandable alert summary:

```html
<article class="sfb-card">
  <span class="sfb-floating-pill sfb-pill-live">
    <span class="sfb-dot" aria-hidden="true"></span>
    Live Sync
  </span>
  <h2 class="sfb-card-title">Production Cluster</h2>
</article>
```

## 3. Why is it useful?
It combines EaseMotion CSS timing tokens (`--ease-speed-medium`, `--ease-ease-bounce`) with modern SaaS status indicators, responsive grid stacking, light/dark color-scheme adaptation, and `@media (prefers-reduced-motion: reduce)` support.
