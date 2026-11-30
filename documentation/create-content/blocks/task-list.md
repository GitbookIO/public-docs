---
hidden: true
description: Add a task list to display tasks that can be completed
---

# Task lists

Task lists allow you to create a list of items with checkboxes that you can check or uncheck.

{% hint style="info" %}
**Note:** Readers of your published site can't check or uncheck these boxes. You can decide which boxes are checked and unchecked when you create the content.
{% endhint %}

### Example of a task list

* [ ] Here’s a task that hasn’t been done
  * [x] Here’s a subtask that has been done, indented using `Tab`.
  * [ ] Here’s a subtask that hasn’t been done.
* [ ] Finally, an item, unindented using `shift` + `tab`.

### Representation in Markdown

```markdown
- [ ] Here’s a task that hasn’t been done
  - [x] Here’s a subtask that has been done, indented using `tab`
  - [ ] Here’s a subtask that hasn’t been done.
- [ ] Finally, an item, unindented using `shift` + `tab`.
```
