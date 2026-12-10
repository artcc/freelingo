import React, { useState } from 'react'
import {
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from '@testing-library/react'
import { expect, it, vi } from 'vitest'
import { NextIntlClientProvider } from 'next-intl'
import { ConfirmDialog } from '@/components/ui/confirm-dialog'

it('keeps focus and destructive confirmation separate from the surrounding form', async () => {
  const onSubmit = vi.fn()
  const onConfirm = vi.fn()

  function Form({ confirming }: { confirming: boolean }) {
    const [open, setOpen] = useState(false)
    return (
      <NextIntlClientProvider
        locale="en"
        messages={{ common: { cancel: 'Cancel' } }}
      >
        <form
          onSubmit={(event) => {
            event.preventDefault()
            onSubmit()
          }}
        >
          <button type="button" onClick={() => setOpen(true)}>
            Remove language
          </button>
          <ConfirmDialog
            open={open}
            title="Remove language?"
            message="This deletes your progress."
            confirmLabel="Delete language"
            danger
            confirming={confirming}
            onCancel={() => setOpen(false)}
            onConfirm={onConfirm}
          />
        </form>
      </NextIntlClientProvider>
    )
  }

  const view = render(<Form confirming={false} />)
  const opener = screen.getByRole('button', { name: 'Remove language' })
  opener.focus()
  fireEvent.click(opener)
  const popup = screen.getByRole('alertdialog', { name: 'Remove language?' })
  expect(popup).toHaveAccessibleDescription('This deletes your progress.')
  const dialog = within(popup)
  const cancel = dialog.getByRole('button', { name: 'Cancel' })
  const confirm = dialog.getByRole('button', { name: 'Delete language' })
  await waitFor(() => expect(cancel).toHaveFocus())
  expect(confirm).toHaveClass('fl-btn-danger')
  fireEvent.click(confirm)
  expect(onConfirm).toHaveBeenCalledOnce()
  expect(onSubmit).not.toHaveBeenCalled()

  view.rerender(<Form confirming />)
  expect(confirm).toBeDisabled()
  expect(cancel).toBeDisabled()
  fireEvent.keyDown(popup, { key: 'Escape' })
  expect(screen.getByRole('alertdialog')).toBeInTheDocument()

  view.rerender(<Form confirming={false} />)
  fireEvent.click(cancel)
  expect(screen.queryByRole('alertdialog')).not.toBeInTheDocument()
  await waitFor(() => expect(opener).toHaveFocus())
  expect(onSubmit).not.toHaveBeenCalled()
})
