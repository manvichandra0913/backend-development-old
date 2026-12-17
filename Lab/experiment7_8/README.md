# Experiments 7–8 — Browser Web Storage

## Aim
Demonstrate the difference between localStorage and sessionStorage by building a small notes page.

## Run
Open `index.html directly in a modern browser. No server or package installation is required.

## Features
- Save a note in localStorage so it remains after the browser is closed.
- Save a temporary note in sessionStorage for the current tab session.
- Display the stored values when the page loads.
- Clear either storage area independently.

## Concepts
- Key/value storage in the browser
- `setItem()`, `getItem()`, and `removeItem()`
- Persistence differences between localStorage and sessionStorage

## Expected result
The local note remains after a reload. The session note remains while the tab session is active. Browser settings and private browsing can affect persistence.

## Verification
Try entering different values, reload the page, and compare the two fields. Capture your own screenshot after running it.