# Reading Progress Bar

A pure-CSS reading progress bar for long articles, driven by the CSS `scroll()` timeline.

- A fixed bar at the top of the page scales from 0 to 100% width as the document is scrolled. No JavaScript.
- Hidden when the user prefers reduced motion, and when the browser does not support `animation-timeline: scroll()`.
- The bar is marked `aria-hidden="true"` because a CSS-only control cannot expose a live `aria-valuenow`. Scroll position is already available through the document.

## Usage

```html
<div class="rp-bar" aria-hidden="true"></div>
```

Copy `style.css` and keep the bar as the first child of `body`.

## Note

Scroll-driven animations are supported in current Chromium and Safari releases, and in recent Firefox. Older browsers simply do not show the bar.
