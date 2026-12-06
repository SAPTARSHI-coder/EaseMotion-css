# Motion Preference Toggle

A pure-CSS "Reduce motion" switch for EaseMotion-style animations.

- Uses `:has()` on `body` to collapse every animation/transition when the checkbox is checked. No JavaScript.
- Also honours the OS-level `@media (prefers-reduced-motion: reduce)`.
- Keyboard accessible (`role="switch"`, visible focus ring).

## Usage
Copy `style.css`, add `<input type="checkbox" id="mp-reduce">` anywhere in the page, and check `demo.html` for the markup.

## Note
`:has()` is supported in all current evergreen browsers. Browsers without it still get the OS-level fallback.
