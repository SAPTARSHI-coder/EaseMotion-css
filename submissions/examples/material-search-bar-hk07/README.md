# Material Design Search Bar Input

## 1. What does this do?
A Material Design 3 filled search input with a floating label, expanding center-out active indicator bar, tonal surface elevation, and a CSS-only clear action when input text is present.

## 2. How is it used?
Place `.msb-field` and `.msb-btn` inside `.msb-form` with `placeholder=" "` on `.msb-input` to drive the floating label transition:

```html
<form class="msb-form" role="search" action="#">
  <div class="msb-field">
    <span class="msb-icon" aria-hidden="true"></span>
    <input id="msb-query" class="msb-input" type="search" placeholder=" " />
    <label class="msb-label" for="msb-query">Search</label>
    <span class="msb-indicator" aria-hidden="true"></span>
  </div>
  <button class="msb-btn" type="submit">Search</button>
</form>
```

## 3. Why is it useful?
It brings Material Design motion choreography (`cubic-bezier(0.2, 0, 0, 1)` and `--ease-speed-fast`) to EaseMotion CSS with zero JavaScript, responsive stacking, and `@media (prefers-reduced-motion: reduce)` fallbacks.
