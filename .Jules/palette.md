## 2024-05-24 - Animated Buttons Focus Traps
**Learning:** Hiding an element with `opacity: 0` and `pointer-events: none` makes it invisible to pointer interactions but leaves it focusable by keyboard, creating confusing invisible stops for screen reader and keyboard users (like a hidden Back to Top button).
**Action:** Use `visibility: hidden` (and toggle to `visibility: visible`) instead. Browsers can still animate properties alongside it and it fully removes the element from the keyboard tab order while hidden.
## 2024-05-24 - Animated Buttons Focus Traps
**Learning:** Hiding an element with `opacity: 0` and `pointer-events: none` makes it invisible to pointer interactions but leaves it focusable by keyboard, creating confusing invisible stops for screen reader and keyboard users (like a hidden Back to Top button).
**Action:** Use `visibility: hidden` (and toggle to `visibility: visible`) instead. Browsers can still animate properties alongside it and it fully removes the element from the keyboard tab order while hidden.
