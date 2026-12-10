---
description: "Button hierarchy, selection, destructive actions, focus and interaction states across FreeLingo."
applyTo: "frontend/src/**/*.tsx, frontend/src/app/globals.css, docs/{index.html,css/style.css}, backend/app/templates/email/*.html"
---

# Buttons and actions

## Choose the element first

- Use `Link` or `a` for destinations and a native button for actions. Style the interactive element itself. Never nest a button inside a link or put a secondary control inside a clickable button.
- In a list, the title or main area opens the item; voting, editing and deleting are independently focusable sibling actions. Keep the primary action reachable by keyboard, and secondary actions discoverable without hover. An icon-only delete action identifies the affected item.
- Use radio inputs for a choice that is confirmed later, checkboxes for independent choices, and `aria-pressed` for toggle buttons. Preserve immediate submission for exercises whose choices are actions. Show a selection indicator in addition to color. Use `aria-expanded` and `aria-controls` for disclosures, or native `details`/`summary`; use `aria-current` for the active navigation destination.

## Choose the emphasis

The shared action classes live in `frontend/src/app/globals.css`. Apply them to native buttons and links, or use `Button`/`buttonVariants` from `components/ui/button.tsx`. Keep layout at the call site (e.g. `w-full`, `sm:w-auto`, `flex-1`); avoid restating a variant's colors, case or type scale.

- **Primary — `fl-btn-primary`:** monochrome, filled. Use it for the action that advances the current task: start, check, submit, complete or save. Give one action primary emphasis per decision group.
- **Brand — `fl-btn-brand`:** petroleum blue. Use for public entry and commercial CTAs, such as starting free or subscribing. When plans are alternatives, only the preferred one gets this emphasis. A successful checkout does not turn every subsequent navigation link into a commercial CTA.
- **Secondary — `fl-btn-secondary`:** neutral border. Use for a substantial alternative, cancel, preview or recovery when retry is the only way forward. Equivalent catalog entries and pagination directions can have equal emphasis.
- **Text — `fl-btn-text`:** subordinate action beside usable content, such as inline retry or help. Keep ordinary links in prose inline; they do not need button padding.
- **Icon — `fl-btn-icon`:** sized hit area for a tool such as close, copy, play or delete. A cross closes; a trash icon deletes. Provide a localized accessible name even when there is a tooltip. Use `aria-hidden` on purely decorative icons.
- **Destructive — `fl-btn-danger-outline` and `fl-btn-danger`:** show the consequence in the initiating action and use solid red in the final destructive confirmation. Prefer a specific verb and object. Deleting a language deletes its associated progress; logging out or closing a panel is neutral. Warn about loss when leaving an unfinished activity actually discards work.
- **Domain controls:** answer cards, word fragments, ratings, segmented filters, audio transport and the circular stop control keep their established shapes and semantics. Distinguish pause from stop. Red can indicate recording, an incorrect answer or an error; pair it with a symbol or text and keep the available action clear.

## Size, typography and states

- Use the interface font, sentence case and a 14 px semibold label for ordinary actions. Keep learned-language typography under `TargetLanguageText`. Allow labels to wrap; avoid fixed-height text controls and forced `nowrap` for translated copy.
- Ordinary actions and icon tools have a minimum 44 px target. `fl-btn-compact` is a modifier for dense tools: it reduces the target to 32 px on wider, fine-pointer devices. Keep a 16–20 px icon inside the target. Width follows context, rather than a global full-width rule.
- Focus must be visible against the surrounding surface in both themes. Shared focus uses a 2 px offset outline. Keep selected, focused, hovered, disabled and busy states distinguishable. Use hover only as reinforcement and respect reduced motion.
- Maintain at least 4.5:1 contrast for active normal-size labels, including hover. Solid danger uses a dedicated label color per theme, independent of error-message text.
- During asynchronous actions, expose the pending state and retain a meaningful localized name. Block a duplicate submission, while keeping independently cancellable operations (e.g. stop recording) available. On failure, identify what can be retried. Never use an ellipsis as the only label.
- In confirmations, place Cancel before the confirming action, focus Cancel initially and restore focus on close when the opener still exists. Keep both controls and dismissal locked while an irreversible operation is being confirmed.
- The static public site and HTML emails use ordinary HTML links for CTAs. Match the hierarchy and readable labels there without depending on React, JavaScript or hover to activate them.
