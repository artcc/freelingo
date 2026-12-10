import { act, fireEvent, render, screen, within } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import { ContactFormModal } from '@/components/ui/contact-form-modal'

vi.mock('next-intl', () => ({
  useTranslations: () => (key: string) => key,
}))

function fillContactForm() {
  const dialog = within(screen.getByRole('dialog', { name: 'title' }))
  fireEvent.change(dialog.getByLabelText('labelEmail'), {
    target: { value: 'learner@example.com' },
  })
  fireEvent.change(dialog.getByLabelText('labelSubject'), {
    target: { value: 'Question' },
  })
  fireEvent.change(dialog.getByLabelText('labelDescription'), {
    target: { value: 'My message' },
  })
  return dialog
}

describe('ContactFormModal', () => {
  it('prevents duplicate submissions and keeps the draft after an error', async () => {
    const pending = Promise.withResolvers<Response>()
    const post = vi
      .spyOn(globalThis, 'fetch')
      .mockReturnValueOnce(pending.promise)
    const onClose = vi.fn()
    render(<ContactFormModal open onClose={onClose} />)
    const dialog = fillContactForm()
    const send = dialog.getByRole('button', { name: 'send' })
    fireEvent.click(send)
    fireEvent.submit(send.closest('form')!)
    expect(post).toHaveBeenCalledTimes(1)
    expect(dialog.getByRole('button', { name: 'close' })).toBeDisabled()
    expect(dialog.getByRole('button', { name: 'cancel' })).toBeDisabled()
    await act(async () => pending.resolve(new Response(null, { status: 502 })))
    expect(dialog.getByRole('alert')).toHaveTextContent('errorGeneric')
    expect(dialog.getByLabelText('labelDescription')).toHaveValue('My message')
    post.mockResolvedValueOnce(new Response(null, { status: 204 }))
    fireEvent.click(send)
    expect(await dialog.findByRole('status')).toHaveTextContent('sent')
    expect(onClose).not.toHaveBeenCalled()
  })

  it('discards a late success after an external close and reopen', async () => {
    const pending = Promise.withResolvers<Response>()
    const post = vi
      .spyOn(globalThis, 'fetch')
      .mockReturnValueOnce(pending.promise)
    const onClose = vi.fn()
    const { rerender } = render(<ContactFormModal open onClose={onClose} />)
    fireEvent.click(fillContactForm().getByRole('button', { name: 'send' }))
    const signal = post.mock.calls[0][1]?.signal
    rerender(<ContactFormModal open={false} onClose={onClose} />)
    expect(signal?.aborted).toBe(true)
    rerender(<ContactFormModal open onClose={onClose} />)
    await act(async () => pending.resolve(new Response(null, { status: 204 })))
    expect(screen.getByLabelText('labelDescription')).toHaveValue('')
    expect(screen.queryByText('sent')).not.toBeInTheDocument()
  })
})
