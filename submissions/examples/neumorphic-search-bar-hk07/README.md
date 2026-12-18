# Neumorphic Search Bar Input

## 1. What does this do?
A soft-UI neumorphic search bar with a recessed input well, extruded submit button with press-in shadow physics, and a CSS-only clear button revealed when text is entered.

## 2. How is it used?
Wrap `.nsb-well` and `.nsb-submit` inside `.nsb-form`:

```html
<form class="nsb-form" role="search" action="#">
  <div class="nsb-well">
    <span class="nsb-lens" aria-hidden="true"></span>
    <input class="nsb-input" type="search" placeholder="Search..." />
    <button class="nsb-reset" type="reset">Clear</button>
  </div>
  <button class="nsb-submit" type="submit">Search</button>
</form>
```

## 3. Why is it useful?
It combines EaseMotion CSS design tokens (`--ease-color-primary`, `--ease-speed-medium`, `--ease-ease-bounce`) with tactile neumorphic elevation, responsive mobile stacking, and `@media (prefers-reduced-motion: reduce)` support without JavaScript.
