/**
 * Tests for Toast component
 */

import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import Toast from '../Toast';

jest.useFakeTimers();

describe('Toast', () => {
  afterEach(() => {
    jest.clearAllTimers();
    jest.clearAllMocks();
  });

  test('should render success toast', () => {
    render(<Toast message="Success message" type="success" />);
    expect(screen.getByText('Success message')).toBeInTheDocument();
  });

  test('should render error toast', () => {
    render(<Toast message="Error message" type="error" />);
    expect(screen.getByText('Error message')).toBeInTheDocument();
  });

  test('should render info toast', () => {
    render(<Toast message="Info message" type="info" />);
    expect(screen.getByText('Info message')).toBeInTheDocument();
  });

  test('should have correct CSS class for success', () => {
    const { container } = render(<Toast message="Test" type="success" />);
    const toast = container.querySelector('.toast');
    expect(toast).toHaveClass('toast-success');
  });

  test('should have correct CSS class for error', () => {
    const { container } = render(<Toast message="Test" type="error" />);
    const toast = container.querySelector('.toast');
    expect(toast).toHaveClass('toast-error');
  });

  test('should have correct CSS class for info', () => {
    const { container } = render(<Toast message="Test" type="info" />);
    const toast = container.querySelector('.toast');
    expect(toast).toHaveClass('toast-info');
  });

  test('should display success icon for success type', () => {
    const { container } = render(<Toast message="Test" type="success" />);
    const icon = container.querySelector('.toast-icon');
    expect(icon.textContent).toBe('✓');
  });

  test('should display error icon for error type', () => {
    const { container } = render(<Toast message="Test" type="error" />);
    const icon = container.querySelector('.toast-icon');
    expect(icon.textContent).toBe('✕');
  });

  test('should display info icon for info type', () => {
    const { container } = render(<Toast message="Test" type="info" />);
    const icon = container.querySelector('.toast-icon');
    expect(icon.textContent).toBe('ℹ');
  });

  test('should hide after duration expires', async () => {
    const { container } = render(
      <Toast message="Temporary message" duration={3000} />
    );

    expect(screen.getByText('Temporary message')).toBeInTheDocument();

    jest.runTimersToTime(3000);

    await waitFor(() => {
      expect(screen.queryByText('Temporary message')).not.toBeInTheDocument();
    });
  });

  test('should use default duration of 3000ms', async () => {
    render(<Toast message="Test" />);

    expect(screen.getByText('Test')).toBeInTheDocument();

    jest.runTimersToTime(3000);

    await waitFor(() => {
      expect(screen.queryByText('Test')).not.toBeInTheDocument();
    });
  });

  test('should call onClose when toast disappears', async () => {
    const onClose = jest.fn();
    render(<Toast message="Test" duration={1000} onClose={onClose} />);

    expect(onClose).not.toHaveBeenCalled();

    jest.runTimersToTime(1000);

    await waitFor(() => {
      expect(onClose).toHaveBeenCalled();
    });
  });

  test('should have aria-live attribute', () => {
    const { container } = render(<Toast message="Test" />);
    const toast = container.querySelector('[role="status"]');
    expect(toast).toHaveAttribute('aria-live', 'polite');
  });

  test('should render with correct role', () => {
    const { container } = render(<Toast message="Test" />);
    const toast = container.querySelector('[role="status"]');
    expect(toast).toBeInTheDocument();
  });

  test('should handle custom duration', async () => {
    render(<Toast message="Quick toast" duration={500} />);

    expect(screen.getByText('Quick toast')).toBeInTheDocument();

    jest.runTimersToTime(500);

    await waitFor(() => {
      expect(screen.queryByText('Quick toast')).not.toBeInTheDocument();
    });
  });

  test('should not render if onClose is not provided', () => {
    render(<Toast message="Test" duration={1000} />);

    expect(screen.getByText('Test')).toBeInTheDocument();

    jest.runTimersToTime(1000);

    // Should still disappear even without onClose
    waitFor(() => {
      expect(screen.queryByText('Test')).not.toBeInTheDocument();
    });
  });

  test('should have toast content div', () => {
    const { container } = render(<Toast message="Test" />);
    const content = container.querySelector('.toast-content');
    expect(content).toBeInTheDocument();
  });

  test('should have toast message span', () => {
    const { container } = render(<Toast message="Test message" />);
    const message = container.querySelector('.toast-message');
    expect(message).toHaveTextContent('Test message');
  });

  test('should support multiple toasts', () => {
    const { container } = render(
      <>
        <Toast message="First" />
        <Toast message="Second" />
      </>
    );

    expect(screen.getByText('First')).toBeInTheDocument();
    expect(screen.getByText('Second')).toBeInTheDocument();

    const toasts = container.querySelectorAll('.toast');
    expect(toasts).toHaveLength(2);
  });

  test('should return null when not visible', async () => {
    const { container, rerender } = render(
      <Toast message="Test" duration={100} />
    );

    expect(screen.getByText('Test')).toBeInTheDocument();

    jest.runTimersToTime(100);

    await waitFor(() => {
      expect(container.firstChild).toBeNull();
    });
  });
});
