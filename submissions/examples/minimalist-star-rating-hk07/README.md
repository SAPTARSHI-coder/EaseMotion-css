# Minimalist Interactive Star Rating

## 1. What does this do?
A minimalist, zero-JavaScript 5-star rating widget built with native radio inputs, CSS `clip-path` star icons, spring-overshoot selection feedback, and live rating status text.

## 2. How is it used?
Wrap five native radio inputs and labels inside a `.sr-stars` container using `flex-direction: row-reverse` so CSS sibling selectors highlight stars `1..N` on hover and selection:

```html
<fieldset class="sr-fieldset">
  <div class="sr-stars">
    <input class="sr-input" type="radio" id="sr-star-5" name="rating" value="5" />
    <label class="sr-label" for="sr-star-5"><span class="sr-star" aria-hidden="true"></span></label>
    <!-- repeat 4 down to 1 -->
  </div>
</fieldset>
```

## 3. Why is it useful?
It demonstrates EaseMotion CSS's zero-dependency philosophy with clean design tokens (`--ease-speed-fast`, `--ease-ease-bounce`), responsive touch targets, keyboard focus-visible rings, and full `@media (prefers-reduced-motion: reduce)` support.
