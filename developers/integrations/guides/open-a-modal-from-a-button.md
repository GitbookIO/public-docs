---
description: Show a modal when a reader selects a custom block button.
---

# Open a modal from a button

This guide builds a block with a button that opens a modal. The modal closes when the reader selects **Close**.

### Before you start

You need a local integration project. Follow the [integration quickstart](../quickstart.md) before continuing.

### Add the component

In your integration entry file, create and register the component:

```typescript
import { createComponent, createIntegration } from '@gitbook/runtime';

const modalTrigger = createComponent({
  componentId: 'modal-example',
  render: async () => (
    <block>
      <button
        label="Open modal"
        onPress={{
          action: '@ui.modal.open',
          componentId: 'modal-content',
          props: {
            message: 'Hello world'
          }
        }}
      />
    </block>
  )
});

const modalContent = createComponent({
  componentId: 'modal-content',
  render: async () => (
    <modal title="Hello world">
      <text>Modal content</text>
      <button
        label="Close"
        onPress={{
          action: '@ui.modal.close',
          returnValue: {}
        }}
      />
    </modal>
  )
});

export default createIntegration({
  components: [modalTrigger, modalContent]
});
```

`@ui.modal.open` renders the component identified by `componentId`. `@ui.modal.close` closes the modal. The close action can return data through `returnValue`.

### Add the block and modal to your manifest

In `gitbook-manifest.yaml`, add both components to the `blocks` list:

```yaml
title: My integration
blocks:
  - id: modal-example
    title: Modal example
  - id: modal-content
    title: Modal content
```

Each `id` must match the `componentId` of its component.

If your integration has configurations or secrets, readers can't open a modal that isn't in this list. Don't add `urlUnfurl` to the modal, because that also stops readers from opening it. See [Blocks](../configurations.md#blocks) for the full rules.

{% hint style="warning" %}
Anyone who can view the page can open a modal in this list, with any `props`. Don't list modals that show private data, such as block settings: people who can edit the space can open them anyway.
{% endhint %}

### Test the block

1. Start your integration with the development command.
2. Insert **Modal example** from the inline palette.
3. Select **Open modal**, then select **Close**.

The modal opens and closes without leaving the page.

### Next steps

Use the [modal](../development/contentkit/component-reference/modal.md) and [button](../development/contentkit/component-reference/button.md) references to customize the interface.
