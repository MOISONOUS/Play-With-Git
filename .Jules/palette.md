## 2026-07-17 - Adding aria-labels to icon-only buttons
**Learning:** The UI heavily relies on icon-only buttons (copy buttons, back to top, sidebar toggles) and inputs without visible labels. Adding `aria-label` attributes significantly improves screen reader accessibility without affecting the visual layout. Careful escaping (like `.replace(/"/g, '&quot;')`) is crucial when dynamically generating these labels based on content to avoid breaking the HTML.
**Action:** Always check icon-only interactive elements and search inputs for missing accessibility labels, especially those generated dynamically via JavaScript string concatenation.

## $(date +%Y-%m-%d) - Adding keyboard navigation to custom DOM elements
**Learning:** Custom interactive elements (like `div` elements used as sidebar items) lack native keyboard support. Making them accessible requires not only adding `tabindex="0"` and `role="button"`, but also explicitly handling key events (`Enter` and `Space`). When dealing with dynamic state (like accordion sections), `aria-expanded` attributes need to be carefully synchronized with the visual state. A global `:focus-visible` styling is essential to provide clear visual feedback to keyboard users without interfering with mouse interaction.
**Action:** Always add keyboard event handlers (`onkeydown`) and `tabindex="0"` to custom interactive DOM elements. Provide a strong global `:focus-visible` style, and ensure ARIA states accurately reflect visual states.

## 2024-05-18 - Providing actionable empty states
**Learning:** When a user performs an action that yields no results (like searching for a non-existent command), a passive "no results" message can cause friction. Adding a clear, one-click call-to-action (like a "Clear search" button) in the empty state immediately provides a way out and significantly improves the UX. Ensuring the button also re-focuses the input makes the recovery process seamless.
**Action:** Always evaluate empty states (no results, empty lists) and add relevant, actionable buttons that help the user return to a productive state.
