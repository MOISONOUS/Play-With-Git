## 2026-07-22 - Focus management on scroll navigation
**Learning:** Using `scrollIntoView` for jump navigation in single-page applications strand the screen reader and keyboard focus at the previous element (like a sidebar navigation link) causing severe accessibility issues.
**Action:** Always sync programmatic focus when jumping scroll position. Call `element.focus({ preventScroll: true })` on the target element and ensure the target element has `tabindex="-1"` so it can receive focus programmatically without disrupting natural tab order.
## 2024-06-25 - SVG Element Keyboard Accessibility
**Learning:** Tooltips bound to SVG elements (like diagram nodes) are invisible to screen readers and keyboard users unless explicitly made focusable. Interactive SVG elements need the same accessibility attributes as standard HTML interactive elements.
**Action:** Always add `tabindex="0"`, `role="img"`, and `aria-label` (matching the tooltip content) to SVG elements that have interactive tooltips. Implement `focusin` and `focusout` event listeners alongside mouse events to trigger the tooltip display.
