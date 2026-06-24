/**
 * Tests for ShareButton component
 */

import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import ShareButton from '../ShareButton';
import * as shareUtils from '../../utils/shareUtils';

jest.mock('../../utils/shareUtils');

describe('ShareButton', () => {
  const mockTitle = 'Test Article Title';
  const mockUrl = 'https://example.com/article';

  beforeEach(() => {
    jest.clearAllMocks();
    // Default mock implementations
    shareUtils.getAvailableShareOptions.mockReturnValue({
      copyToClipboard: true,
      webShare: true,
      twitter: true
    });
  });

  test('should render share button', () => {
    render(<ShareButton title={mockTitle} url={mockUrl} />);
    const button = screen.getByRole('button', { name: /share/i });
    expect(button).toBeInTheDocument();
  });

  test('should not render when no share options available', () => {
    shareUtils.getAvailableShareOptions.mockReturnValue({
      copyToClipboard: false,
      webShare: false,
      twitter: false
    });

    const { container } = render(<ShareButton title={mockTitle} url={mockUrl} />);
    expect(container.firstChild).toBeNull();
  });

  test('should open menu when button clicked', () => {
    render(<ShareButton title={mockTitle} url={mockUrl} />);
    const button = screen.getByRole('button', { name: /share/i });

    fireEvent.click(button);

    const copyOption = screen.getByText(/copy link/i);
    expect(copyOption).toBeInTheDocument();
  });

  test('should close menu when button clicked again', () => {
    render(<ShareButton title={mockTitle} url={mockUrl} />);
    const button = screen.getByRole('button', { name: /share/i });

    fireEvent.click(button);
    expect(screen.getByText(/copy link/i)).toBeInTheDocument();

    fireEvent.click(button);
    expect(screen.queryByText(/copy link/i)).not.toBeInTheDocument();
  });

  test('should show copy link option when available', () => {
    shareUtils.getAvailableShareOptions.mockReturnValue({
      copyToClipboard: true,
      webShare: false,
      twitter: false
    });

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));

    expect(screen.getByText(/copy link/i)).toBeInTheDocument();
  });

  test('should show web share option when available', () => {
    shareUtils.getAvailableShareOptions.mockReturnValue({
      copyToClipboard: false,
      webShare: true,
      twitter: false
    });

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));

    expect(screen.getByText(/^Share$/)).toBeInTheDocument();
  });

  test('should show twitter option when available', () => {
    shareUtils.getAvailableShareOptions.mockReturnValue({
      copyToClipboard: false,
      webShare: false,
      twitter: true
    });

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));

    expect(screen.getByText(/twitter/i)).toBeInTheDocument();
  });

  test('should call copyArticleLink when copy link clicked', async () => {
    shareUtils.copyArticleLink.mockResolvedValue(true);

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));
    fireEvent.click(screen.getByText(/copy link/i));

    await waitFor(() => {
      expect(shareUtils.copyArticleLink).toHaveBeenCalledWith(mockTitle, mockUrl);
    });
  });

  test('should call shareViaWebShare when web share clicked', async () => {
    shareUtils.shareViaWebShare.mockResolvedValue(true);

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));
    fireEvent.click(screen.getByText(/^Share$/));

    await waitFor(() => {
      expect(shareUtils.shareViaWebShare).toHaveBeenCalledWith(mockTitle, mockUrl);
    });
  });

  test('should call shareToTwitter when twitter option clicked', () => {
    shareUtils.shareToTwitter.mockImplementation(() => {});

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));
    fireEvent.click(screen.getByText(/twitter/i));

    expect(shareUtils.shareToTwitter).toHaveBeenCalledWith(mockTitle, mockUrl);
  });

  test('should show success toast on successful copy', async () => {
    shareUtils.copyArticleLink.mockResolvedValue(true);

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));
    fireEvent.click(screen.getByText(/copy link/i));

    await waitFor(() => {
      expect(screen.getByText(/link copied/i)).toBeInTheDocument();
    });
  });

  test('should show error toast on failed copy', async () => {
    shareUtils.copyArticleLink.mockResolvedValue(false);

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));
    fireEvent.click(screen.getByText(/copy link/i));

    await waitFor(() => {
      expect(screen.getByText(/failed to copy/i)).toBeInTheDocument();
    });
  });

  test('should close menu after selecting option', async () => {
    shareUtils.copyArticleLink.mockResolvedValue(true);

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));

    const copyLinkBtn = screen.getByText(/copy link/i);
    fireEvent.click(copyLinkBtn);

    await waitFor(() => {
      expect(screen.queryByText(/copy link/i)).not.toBeInTheDocument();
    });
  });

  test('should close menu when clicking outside', () => {
    const { container } = render(
      <div>
        <ShareButton title={mockTitle} url={mockUrl} />
        <div data-testid="outside">Outside element</div>
      </div>
    );

    fireEvent.click(screen.getByRole('button', { name: /share/i }));
    expect(screen.getByText(/copy link/i)).toBeInTheDocument();

    fireEvent.mouseDown(screen.getByTestId('outside'));
    expect(screen.queryByText(/copy link/i)).not.toBeInTheDocument();
  });

  test('should have proper accessibility attributes', () => {
    render(<ShareButton title={mockTitle} url={mockUrl} />);
    const button = screen.getByRole('button', { name: /share/i });

    expect(button).toHaveAttribute('aria-label');
    expect(button).toHaveAttribute('aria-expanded', 'false');

    fireEvent.click(button);
    expect(button).toHaveAttribute('aria-expanded', 'true');
  });

  test('should handle all three share options', () => {
    shareUtils.getAvailableShareOptions.mockReturnValue({
      copyToClipboard: true,
      webShare: true,
      twitter: true
    });

    render(<ShareButton title={mockTitle} url={mockUrl} />);
    fireEvent.click(screen.getByRole('button', { name: /share/i }));

    expect(screen.getByText(/copy link/i)).toBeInTheDocument();
    expect(screen.getByText(/twitter/i)).toBeInTheDocument();
    // Note: Second Share button is the web share option
    const shareButtons = screen.getAllByText(/^Share$/);
    expect(shareButtons.length).toBeGreaterThan(0);
  });
});
