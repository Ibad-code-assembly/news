/**
 * Tests for shareUtils.js
 *
 * Tests sharing functionality including:
 * - Text generation
 * - Clipboard operations
 * - Web Share API
 * - Twitter sharing
 */

import {
  copyToClipboard,
  generateShareText,
  shareViaWebShare,
  isWebShareAvailable,
  shareToTwitter,
  copyArticleLink,
  getAvailableShareOptions
} from '../shareUtils';

describe('shareUtils', () => {
  const mockTitle = 'Test Article Title';
  const mockUrl = 'https://example.com/article';

  afterEach(() => {
    jest.clearAllMocks();
  });

  describe('generateShareText', () => {
    test('should generate correct share text format', () => {
      const result = generateShareText(mockTitle, mockUrl);
      expect(result).toBe(
        `Interesting article: ${mockTitle} - ${mockUrl} via SmartNewsSummarizer`
      );
    });

    test('should include title in share text', () => {
      const result = generateShareText(mockTitle, mockUrl);
      expect(result).toContain(mockTitle);
    });

    test('should include URL in share text', () => {
      const result = generateShareText(mockTitle, mockUrl);
      expect(result).toContain(mockUrl);
    });

    test('should include attribution in share text', () => {
      const result = generateShareText(mockTitle, mockUrl);
      expect(result).toContain('SmartNewsSummarizer');
    });

    test('should handle special characters in title', () => {
      const specialTitle = 'Test "Article" & More!';
      const result = generateShareText(specialTitle, mockUrl);
      expect(result).toContain(specialTitle);
    });

    test('should handle long URLs', () => {
      const longUrl = 'https://example.com/article/very/long/path?param=value&other=123';
      const result = generateShareText(mockTitle, longUrl);
      expect(result).toContain(longUrl);
    });
  });

  describe('copyToClipboard', () => {
    test('should use Clipboard API if available', async () => {
      const mockWrite = jest.fn().mockResolvedValue(undefined);
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: mockWrite },
        configurable: true
      });
      Object.defineProperty(window, 'isSecureContext', {
        value: true,
        configurable: true
      });

      const result = await copyToClipboard('test text');

      expect(mockWrite).toHaveBeenCalledWith('test text');
      expect(result).toBe(true);
    });

    test('should return false on Clipboard API error', async () => {
      const mockWrite = jest.fn().mockRejectedValue(new Error('Copy failed'));
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: mockWrite },
        configurable: true
      });
      Object.defineProperty(window, 'isSecureContext', {
        value: true,
        configurable: true
      });

      const result = await copyToClipboard('test text');

      expect(result).toBe(false);
    });

    test('should use fallback method when Clipboard API unavailable', async () => {
      Object.defineProperty(navigator, 'clipboard', {
        value: undefined,
        configurable: true
      });

      const mockExecCommand = jest.fn().mockReturnValue(true);
      document.execCommand = mockExecCommand;

      const result = await copyToClipboard('test text');

      expect(result).toBe(true);
      expect(mockExecCommand).toHaveBeenCalledWith('copy');
    });

    test('should copy correct text to clipboard', async () => {
      const mockWrite = jest.fn().mockResolvedValue(undefined);
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: mockWrite },
        configurable: true
      });
      Object.defineProperty(window, 'isSecureContext', {
        value: true,
        configurable: true
      });

      const textToCopy = 'Important text';
      await copyToClipboard(textToCopy);

      expect(mockWrite).toHaveBeenCalledWith(textToCopy);
    });
  });

  describe('copyArticleLink', () => {
    test('should copy article link with proper format', async () => {
      const mockWrite = jest.fn().mockResolvedValue(undefined);
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: mockWrite },
        configurable: true
      });
      Object.defineProperty(window, 'isSecureContext', {
        value: true,
        configurable: true
      });

      await copyArticleLink(mockTitle, mockUrl);

      const expectedText = generateShareText(mockTitle, mockUrl);
      expect(mockWrite).toHaveBeenCalledWith(expectedText);
    });

    test('should return true on success', async () => {
      const mockWrite = jest.fn().mockResolvedValue(undefined);
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: mockWrite },
        configurable: true
      });
      Object.defineProperty(window, 'isSecureContext', {
        value: true,
        configurable: true
      });

      const result = await copyArticleLink(mockTitle, mockUrl);

      expect(result).toBe(true);
    });

    test('should return false on failure', async () => {
      const mockWrite = jest.fn().mockRejectedValue(new Error('Failed'));
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: mockWrite },
        configurable: true
      });
      Object.defineProperty(window, 'isSecureContext', {
        value: true,
        configurable: true
      });

      const result = await copyArticleLink(mockTitle, mockUrl);

      expect(result).toBe(false);
    });
  });

  describe('isWebShareAvailable', () => {
    test('should return true if navigator.share exists', () => {
      Object.defineProperty(navigator, 'share', {
        value: jest.fn(),
        configurable: true
      });

      const result = isWebShareAvailable();

      expect(result).toBe(true);
    });

    test('should return false if navigator.share does not exist', () => {
      Object.defineProperty(navigator, 'share', {
        value: undefined,
        configurable: true
      });

      const result = isWebShareAvailable();

      expect(result).toBe(false);
    });
  });

  describe('shareViaWebShare', () => {
    test('should call navigator.share with correct parameters', async () => {
      const mockShare = jest.fn().mockResolvedValue(undefined);
      Object.defineProperty(navigator, 'share', {
        value: mockShare,
        configurable: true
      });

      await shareViaWebShare(mockTitle, mockUrl);

      expect(mockShare).toHaveBeenCalledWith(
        expect.objectContaining({
          title: 'SmartNewsSummarizer',
          text: generateShareText(mockTitle, mockUrl),
          url: mockUrl
        })
      );
    });

    test('should return true on successful share', async () => {
      const mockShare = jest.fn().mockResolvedValue(undefined);
      Object.defineProperty(navigator, 'share', {
        value: mockShare,
        configurable: true
      });

      const result = await shareViaWebShare(mockTitle, mockUrl);

      expect(result).toBe(true);
    });

    test('should return false if Web Share API unavailable', async () => {
      Object.defineProperty(navigator, 'share', {
        value: undefined,
        configurable: true
      });

      const result = await shareViaWebShare(mockTitle, mockUrl);

      expect(result).toBe(false);
    });

    test('should handle user cancellation gracefully', async () => {
      const abortError = new Error('Aborted');
      abortError.name = 'AbortError';
      const mockShare = jest.fn().mockRejectedValue(abortError);
      Object.defineProperty(navigator, 'share', {
        value: mockShare,
        configurable: true
      });

      const result = await shareViaWebShare(mockTitle, mockUrl);

      expect(result).toBe(false);
    });
  });

  describe('shareToTwitter', () => {
    test('should open Twitter share URL', () => {
      const mockOpen = jest.fn();
      global.window.open = mockOpen;

      shareToTwitter(mockTitle, mockUrl);

      const shareText = generateShareText(mockTitle, mockUrl);
      const expectedUrl = `https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}`;

      expect(mockOpen).toHaveBeenCalledWith(expectedUrl, '_blank', 'width=550,height=420');
    });

    test('should properly encode share text for Twitter', () => {
      const mockOpen = jest.fn();
      global.window.open = mockOpen;

      const specialTitle = 'Article with "quotes" & ampersand';
      shareToTwitter(specialTitle, mockUrl);

      const shareText = generateShareText(specialTitle, mockUrl);
      expect(mockOpen).toHaveBeenCalled();

      // Verify the URL is properly encoded
      const callArgs = mockOpen.mock.calls[0][0];
      expect(callArgs).toContain('text=');
      // Verify it's encoded (should contain %20 for spaces, etc.)
      expect(callArgs).toMatch(/text=Interesting%20article/);
    });

    test('should use correct Twitter window dimensions', () => {
      const mockOpen = jest.fn();
      global.window.open = mockOpen;

      shareToTwitter(mockTitle, mockUrl);

      const windowSpecs = mockOpen.mock.calls[0][2];
      expect(windowSpecs).toContain('width=550');
      expect(windowSpecs).toContain('height=420');
    });
  });

  describe('getAvailableShareOptions', () => {
    test('should always include copyToClipboard', () => {
      const options = getAvailableShareOptions();
      expect(options.copyToClipboard).toBe(true);
    });

    test('should always include twitter', () => {
      const options = getAvailableShareOptions();
      expect(options.twitter).toBe(true);
    });

    test('should include webShare if available', () => {
      const mockShare = jest.fn();
      Object.defineProperty(navigator, 'share', {
        value: mockShare,
        configurable: true
      });

      const options = getAvailableShareOptions();
      expect(options.webShare).toBe(true);
    });

    test('should not include webShare if unavailable', () => {
      Object.defineProperty(navigator, 'share', {
        value: undefined,
        configurable: true
      });

      const options = getAvailableShareOptions();
      expect(options.webShare).toBe(false);
    });

    test('should return object with all expected keys', () => {
      const options = getAvailableShareOptions();
      expect(options).toHaveProperty('copyToClipboard');
      expect(options).toHaveProperty('webShare');
      expect(options).toHaveProperty('twitter');
    });
  });
});
