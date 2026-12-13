# Back Public Announcement - Issue 89486

## What does this do?

This is a self-contained announcement card that presents EaseMotion.css as back public after its temporary private maintenance phase, with a clear invitation to re-star and fork the repository.

## How is it used?

Open `demo.html` directly in a browser. The card uses raw contributor class names from `style.css`:

```html
<section class="back-public-card" aria-labelledby="back-public-title">
  <h1 id="back-public-title" class="back-public-title">
    EaseMotion.css is back public
  </h1>
  <a
    class="back-public-button back-public-button-primary"
    href="https://github.com/SAPTARSHI-coder/EaseMotion-css/stargazers"
    >Re-star the repository</a
  >
  <a
    class="back-public-button back-public-button-secondary"
    href="https://github.com/SAPTARSHI-coder/EaseMotion-css/fork"
    >Fork to showcase your work</a
  >
</section>
```

The status list records the points from the issue body: the repository history and development record are preserved, existing contributors remain part of the project history, and public contribution activity resumes after the private phase.

## Why is it useful?

A short, readable announcement makes the visibility change impossible to miss for returning visitors and contributors. It thanks past contributors, which matches the maintainer announcement in issue 89486, and it gives returning users one obvious next action: re-star or fork the project. The entrance animation is subtle, keyboard focus is visible, and all motion is disabled under `prefers-reduced-motion`.

## Accessibility notes

- Semantic `main` and `section` landmarks with an `aria-labelledby` heading.
- Visible `:focus-visible` outline on both action links.
- Entrance and hover motion removed when the user prefers reduced motion.

## Issue reference

Issue #89486: "EaseMotion.css is Officially BACK PUBLIC! (Re-star and Fork to Showcase Your Contributions)". The issue body describes the temporary private phase that preceded this announcement, so this showcase presents that phase as concluded rather than current.
