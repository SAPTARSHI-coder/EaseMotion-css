# Radio Cards

A pure-CSS radio group styled as cards, for plan pickers and similar choices.

- Uses a real `<fieldset>`, `<legend>`, and `<input type="radio">`, so arrow keys and the space bar work as they do in a normal radio group.
- The selected card is highlighted with `:has(input:checked)`. Focus is shown with `:focus-visible`.
- Transitions are disabled when the user prefers reduced motion.

## Usage

```html
<label class="rc-card">
  <input type="radio" name="plan" value="pro" />
  <span class="rc-card-body">
    <span class="rc-name">Pro</span>
    <span class="rc-price">$12 / month</span>
    <span class="rc-copy">Custom themes and email support.</span>
  </span>
</label>
```

Copy `style.css` and keep each radio input inside its label.

## Note

`:has()` is supported in current evergreen browsers. Without it, the radios still work, but the selected card will not change colour.
