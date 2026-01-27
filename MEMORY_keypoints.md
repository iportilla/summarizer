# Memory: Key Points Summarization Option

This memory file documents the changes made to add a "Key points" summarization option to the `summarizer` project.

## Changes Overview

The objective was to add an option to summarize text into a maximum of five bullet points.

### 1. Frontend Changes (`index.html`)

Added a new `<option>` to the `Summary style` dropdown.

**File:** `index.html`

```html
<!-- Inside <select id="style"> -->
<option value="keypoints">Key points (max 5 bullets)</option>
```

**Context:**
```diff
         <select id="style">
           <option value="bullets">Bullet points</option>
+          <option value="keypoints">Key points (max 5 bullets)</option>
           <option value="paragraph">One paragraph</option>
           <option value="study">Study notes (key terms + takeaways)</option>
         </select>
```

### 2. Backend Changes (`server.py`)

Updated the `build_prompt` function to handle the new `keypoints` style.

**File:** `server.py`

**Prompt Logic:**
Added `"keypoints"` to the `style_guide` dictionary.

```python
    style_guide = {
        "bullets": "Return bullet points only. No intro.",
        "keypoints": "Return between 1 and 5 key bullet points summarizing the text. No intro or outro.",
        "paragraph": "Return a single clear paragraph. No bullet points.",
        "study": "Return: (1) Key terms (3–6), (2) Main ideas (bullets), (3) One takeaway question.",
    }.get(style, "Return bullet points only. No intro.")
```

**Context:**
```diff
     style_guide = {
         "bullets": "Return bullet points only. No intro.",
+        "keypoints": "Return between 1 and 5 key bullet points summarizing the text. No intro or outro.",
         "paragraph": "Return a single clear paragraph. No bullet points.",
         "study": "Return: (1) Key terms (3–6), (2) Main ideas (bullets), (3) One takeaway question.",
     }.get(style, "Return bullet points only. No intro.")
```

## Prompt Sent to AI

When "Key points" is selected, the prompt construction includes:
- `length_guide`: (Depends on the length selector, e.g., "short", "medium", "long")
- `style_guide`: "Return between 1 and 5 key bullet points summarizing the text. No intro or outro."
