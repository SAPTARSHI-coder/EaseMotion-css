# Pastel Animated Search Bar Input

## 1. What does this do?
A soft pastel pill-shaped search bar that smoothly widens on focus with a lavender halo, animates its CSS-only search icon, and reveals a native reset button as soon as text is entered without any JavaScript.

## 2. How is it used?
Place the form markup with `.ps-search-form`, `.ps-icon`, `.ps-input`, `.ps-clear`, and `.ps-submit`:

```html
<form class="ps-search-form" role="search" action="#">
  <span class="ps-icon" aria-hidden="true"></span>
  <input class="ps-input" type="search" placeholder="Search..." />
  <button class="ps-clear" type="reset">Clear</button>
  <button class="ps-submit" type="submit">Go</button>
</form>
```

## 3. Why is it useful?
It pairs EaseMotion's zero-JavaScript interaction model and motion tokens (`--ease-speed-medium`, `--ease-ease-bounce`) with pastel UI aesthetics, responsive sizing, and `@media (prefers-reduced-motion: reduce)` fallbacks.
