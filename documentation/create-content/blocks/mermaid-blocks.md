---
description: Add a Mermaid block to create diagrams in GitBook using Mermaid syntax
---

# Mermaid blocks

Mermaid blocks let you create diagrams using the [Mermaid](https://mermaid.ai/) syntax.

Use them when you want to show flows, sequences, states, or relationships in a format that's easy to update.

### Add a Mermaid block

1. Place your cursor on an empty line and type `/`.
2. Click **Mermaid** in the insert menu.
3. Enter or paste your Mermaid syntax. GitBook renders the diagram automatically.

You can also click the **+** to the left of any line in the editor and click **Mermaid**.

### View diagrams on your published site

Readers can pan and zoom Mermaid diagrams on your published site, which makes large diagrams easier to explore. The toolbar on each diagram includes:

* **Zoom in** and **Zoom out**
* **Reset view**, to return the diagram to its original position and size
* **View in full page**, to open the diagram in a fullscreen view
* **Copy**

### Example

```mermaid
flowchart TD
    A[Open the insert palette] --> B[Select Mermaid]
    B --> C[Add Mermaid syntax]
    C --> D[GitBook renders the diagram]
```

### Representation in Markdown

````markdown
```mermaid
flowchart TD
    A[Open the insert palette] --> B[Select Mermaid]
    B --> C[Add Mermaid syntax]
    C --> D[GitBook renders the diagram]
```
````

GitBook renders code blocks with the `mermaid` language identifier as native Mermaid blocks.<br>

### Troubleshooting

If your Mermaid diagram isn't rendering, check these common causes:

* **Syntax errors** — review your Mermaid code for typos, compare it with examples in the Mermaid documentation, or test it in the [Mermaid Live Editor](https://mermaid.live/) to isolate the issue.
* **Code block instead of Mermaid block** — Mermaid code won't render inside a standard code block. Press `/` and select **Mermaid** to insert the right block type.
* **Older Mermaid content** — Mermaid is a native block, so no integration is needed. If you created Mermaid content before native block support, GitBook converts it automatically the next time you edit the page.
