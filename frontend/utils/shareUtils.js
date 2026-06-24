/**
 * Share Utilities
 *
 * Provides functions for sharing articles via:
 * - Clipboard (copy to clipboard)
 * - Web Share API (mobile native share)
 * - Twitter/X (pre-filled tweet)
 */

/**
 * Copy text to clipboard
 *
 * @param {string} text - Text to copy
 * @returns {Promise<boolean>} - True if successful, false otherwise
 */
export const copyToClipboard = async (text) => {
  try {
    if (navigator.clipboard && window.isSecureContext) {
      // Use modern Clipboard API if available
      await navigator.clipboard.writeText(text);
      return true;
    } else {
      // Fallback for older browsers or non-secure context
      const textArea = document.createElement('textarea');
      textArea.value = text;
      textArea.style.position = 'fixed';
      textArea.style.left = '-999999px';
      document.body.appendChild(textArea);

      textArea.select();
      const success = document.execCommand('copy');
      document.body.removeChild(textArea);

      return success;
    }
  } catch (error) {
    console.error('Failed to copy to clipboard:', error);
    return false;
  }
};

/**
 * Generate share text for an article
 *
 * @param {string} title - Article title
 * @param {string} url - Article URL
 * @returns {string} - Formatted share text
 */
export const generateShareText = (title, url) => {
  return `Interesting article: ${title} - ${url} via SmartNewsSummarizer`;
};

/**
 * Share via Web Share API (mobile)
 *
 * @param {string} title - Article title
 * @param {string} url - Article URL
 * @returns {Promise<boolean>} - True if successful, false otherwise
 */
export const shareViaWebShare = async (title, url) => {
  if (!navigator.share) {
    console.warn('Web Share API not available');
    return false;
  }

  try {
    const shareText = generateShareText(title, url);
    await navigator.share({
      title: 'SmartNewsSummarizer',
      text: shareText,
      url: url
    });
    return true;
  } catch (error) {
    if (error.name === 'AbortError') {
      // User cancelled the share dialog
      console.log('Share cancelled');
    } else {
      console.error('Share failed:', error);
    }
    return false;
  }
};

/**
 * Check if Web Share API is available
 *
 * @returns {boolean} - True if available
 */
export const isWebShareAvailable = () => {
  return !!navigator.share;
};

/**
 * Share to Twitter/X with pre-filled text
 *
 * @param {string} title - Article title
 * @param {string} url - Article URL
 */
export const shareToTwitter = (title, url) => {
  const shareText = generateShareText(title, url);
  const twitterUrl = `https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}`;
  window.open(twitterUrl, '_blank', 'width=550,height=420');
};

/**
 * Copy article link to clipboard
 *
 * @param {string} title - Article title
 * @param {string} url - Article URL
 * @returns {Promise<boolean>} - True if successful
 */
export const copyArticleLink = async (title, url) => {
  const shareText = generateShareText(title, url);
  return copyToClipboard(shareText);
};

/**
 * Get available share options for current browser
 *
 * @returns {Object} - Available share options
 */
export const getAvailableShareOptions = () => {
  return {
    copyToClipboard: true,
    webShare: isWebShareAvailable(),
    twitter: true
  };
};
