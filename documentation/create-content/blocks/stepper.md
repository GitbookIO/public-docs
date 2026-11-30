---
description: "Add a step-by-step guide to a page —\_perfect for guides, walkthroughs and technical troubleshooting processes"
---

# Stepper

Stepper blocks let you break down a tutorial or guide into separate but clearly linked steps. Each step can contain multiple different blocks, allowing you to add detailed information.

### Example

{% stepper %}
{% step %}
#### Add a stepper block

To add a stepper block, hit `/` on an empty line or click the `+` on the left of the editor and select **Stepper** from the insert menu.
{% endstep %}

{% step %}
#### Add some content

Once you’ve inserted your stepper block, you can start adding content to it — including code blocks, drawings, images and much more.
{% endstep %}

{% step %}
#### Add more steps

Click the `+` below the step numbers or hit `Enter` twice to add another step to your stepper block. You can remove or change the style of the step header or step body if you wish.
{% endstep %}
{% endstepper %}

### Split and merge steppers

To split a stepper into two, go to the body of a step and press `Enter` three times. This creates an empty block between the steps, and the steps after it become a separate stepper.

To merge two steppers, remove the empty block between them.

### Link to a step

Headings inside a step get their own [anchor links](heading.md#anchor-links), so you can link readers straight to a specific step.

## Representation in Markdown

```markdown
## Example

{% stepper %}
{% step %}
### Step 1 title
Step 1 text
{% endstep %}

{% step %}
### Step 2 title
Step 2 text
{% endstep %}
{% endstepper %}
```

### Limitations

There are some limitations on which blocks you can create inside of a stepper block — for example, you cannot add expandable blocks or another stepper block. See all the blocks you can add by starting a new line within a stepper block and pressing `/` to bring up the insert palette.
