---
description: "Task-based dialog sizes, scrolling, keyboard focus, dismissal and pending form actions in FreeLingo."
applyTo: "frontend/src/components/ui/{modal,confirm-dialog,contact-form-modal}.tsx, frontend/src/app/globals.css, frontend/src/**/*.tsx"
---

# Modals

## Choose the width by task

Use `Modal` from `frontend/src/components/ui/modal.tsx`. Dimensions are maximum widths, not fixed widths:

- `confirm` — 24 rem (384 px at the default font size). Use `ConfirmDialog` for a decision with Cancel and a confirming action. Its existing props supply the title, message, error and pending state.
- `form` — 28 rem (448 px). Use for Contact, new feedback, reviews, admin user creation and the What's New announcement.
- `list` — 42 rem (672 px). Use for choosing a study language, reviewing campaign delivery batches and viewing the lessons of a unit.
- `tour` — 48 rem (768 px). The onboarding tour needs room for its illustration and copy.

Centered panels leave at least 1 rem on each side and have a maximum height of `calc(100dvh - 2rem)`. Unit detail is a bottom sheet below `sm`: full width, anchored to the bottom, with the same scrollable lesson list.

## Content and actions

- Keep the title and close action in a non-shrinking header. Place the main content in `.fl-modal-body` so that it scrolls independently; put persistent actions in a non-shrinking footer. A form enclosing both needs `flex min-h-0 flex-col`. If the footer sits outside the form, associate its submit button with the form by ID.
- Use a visible localized `ModalTitle` and `ModalDescription` where a short description is useful. Associate field labels with their inputs. Use [Buttons and actions](buttons.instructions.md) for action hierarchy and destructive styling.
- The Base UI portal contains focus and locks background interaction and scrolling. Default focus follows the input method; explicitly focus Cancel for confirmations and the title for reading or navigating long content. Return focus to the opener if it is still available.
- Use `ModalClose` for dismissal. Escape follows the same close path as the visible control. Outside presses can be disabled where discarding a draft or recording a dismissal would be unexpected. Do not install independent document-level Escape listeners.
- A submit handler must prevent duplicate requests. When closing would hide the outcome of an in-flight mutation, set `busy` and disable dismissal and conflicting actions. A confirmed background job may continue after the dialog closes.
- Distinguish an explicit rejection from an unknown outcome (timeout, lost response, or server error after a possible commit). Preserve the draft, explain that the operation may have succeeded, and do not offer the same mutation again until domain-specific reconciliation establishes that retry is safe. If only a read can establish the outcome, retry that read rather than the mutation. Keep the dialog closable where appropriate.
